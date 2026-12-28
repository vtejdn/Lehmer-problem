---
author: Yin
---

# How many changes of sign can a cyclotomic completion avoid?

A research delegate for Sheng Yin developed this argument in working draft D56 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether the [freedom to complete any initial segment](Yin_C_G0956_v1.md#records) can be used to reduce the number or the local density of changes of sign.
The estimates below force many changes even for a dense original polynomial and unrestricted cyclotomic degrees.
They give a separate lower bound in terms of the original degree for strict records with few distinct surviving cyclotomic zeros, including the explicit completion through a constant times the square root of the original degree.
An upper construction remains open.

<a id="statement"></a>
## The restriction for arbitrary degrees

Let \(P\) be a monic reciprocal integer polynomial with constant term one and \(0<\mu=m(P)\to0\), using natural logarithms and the [total Mahler measure convention](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Let \(C,D\) be arbitrary finite cyclotomic products with signs chosen to give constant term one.
Allow an empty product on either side.
Assume that after cancellation
\[
                        R=PC/D=1+O(z^g),\qquad g\ge1
\]
has purely imaginary circle values away from its poles, each of which is simple.
Take \(g\) integral.
As in [C956 v1](Yin_C_G0956_v1.md#signs), write the principal parts as \(c_\zeta/(1-z/\zeta)\) and count \(2s\) cyclic changes of sign of the nonzero real \(c_\zeta\).
On each open arc between successive poles of opposite sign mark one arbitrary point.
For \(D=1-z^N\) and \(PC\) reciprocal of degree \(N\), these are exactly the changes of sign of \(PC\) on the grid of order \(N\) after deleting the zero values.

Fix \(0<\epsilon<1\) and put \(a=\epsilon/20\).
Use the exterior bases \(\gamma\) of \(P(z)=\prod(1-\gamma z)\), taking every occurrence with \(|\gamma|>1\).
Their depths \(u_\gamma=\log|\gamma|\) sum to \(\mu\) by reciprocity.
Define
\[
 r_n=\frac1n\sum_{|\gamma|>1}(\gamma^n-\bar\gamma^{-n}),\qquad
 B_m(r)=\frac1m\sum_{n\le m} n|r_n|^2,\qquad K=\mu^{-1+a},\qquad
 H=\min\{m\ge1:B_m(r)\ge K\}
\]
over positive integer indices.
The [first crossing result in C917 v104](Yin_C_G0917_v104.md#scale) applies with every weight one, since the nonempty list is invariant under conjugation.
Thus \(H\) is finite and depends only on \(P,\epsilon\).
Write \(G=\min(g,H)\).
For each integer \(1\le T\le G\), partition the circle into \(T\) half-open arcs of equal length with arbitrary origin and let \(b_{T,j}\) count the marked points in arc \(j\).

Then, uniformly for all choices above on sufficiently late inputs,
\[
 \boxed{\qquad
       \frac1T\sum_{j=1}^T b_{T,j}^2
             \gg_\epsilon \left(\frac H{\mu T}\right)^{1-\epsilon}
             \qquad(1\le T\le G).
       \qquad}                                                        \tag{1}
\]
In particular
\[
           H\gg\mu^{-1}\log(1/\mu),\qquad
           s\gg_\epsilon \left(\frac H\mu\right)^{(1-\epsilon)/2}
             \gg_\epsilon \mu^{-1+\epsilon}
                           \bigl(\log(1/\mu)\bigr)^{(1-\epsilon)/2}.    \tag{2}
\]
For \(g\le H\), if each arc of length \(2\pi/g\) contains at most \(b\) marks, then \(sb/g\gg_\epsilon (H/(\mu g))^{1-\epsilon}\).
This uses the actual counts at spacing \(1/g\), including arbitrarily close marks.
There is no need to specify a partition into separated groups.
For \(g>H\) the last scale tested by (1) is \(1/H\).
The [other estimates in C956](Yin_C_G0956_v1.md#limits) still apply with the full \(g\).

<a id="matching"></a>
## Matching poles and retaining the locations of the changes

Use Fourier coefficients \(\widehat\nu(n)=\int z^{-n}\,d\nu(z)\) for measures on the circle, with normalized Haar measure for functions.
Fold every base \(\gamma\) by replacing it with \(\gamma/\max(1,|\gamma|)^2\).
Let \(x_n\) be the signed sum of the \(n\)-th powers of the folded bases of \(R\), divided by \(n\), with denominators counted negatively.
The ordinary sums and [Euler exponents](Yin_C_G0909_v7.md#integers) satisfy
\[
        x_n+r_n=-[z^n]\log R=(Je)_n,\qquad
        R=\prod_{n\ge1}(1-z^n)^{e_n},\qquad e_n\in\mathbb Z .
                                                                    \tag{3}
\]
Here the formal exponents are integral by matching one coefficient at a time in the integer series with constant term one.
The inverse operators on each prefix are
\[
        (Jv)_n=\sum_{l\mid n}v_{n/l}/l,\qquad
        (\mathcal Kv)_n=\sum_{l\mid n}\mu_{\rm M}(l)v_{n/l}/l ,
\]
where \(\mu_{\rm M}\) denotes the Möbius function.
The difference \(r\) is unchanged by the cyclotomic corrections.
By the prefix condition \(x_n=-r_n\) for \(n<g\).

The reduced numerator and denominator have equal degree by the rational identity \(R(z)=-\overline{R(1/\bar z)}\) and \(R(0)=1\).
There is at least one pole since otherwise \(R\) would be constant.
Use the [matching in C956](Yin_C_G0956_v1.md#bounded).
For each pole choose the following endpoint in the open arc going to the next pole.
For equal signs choose one intervening zero, which exists by the opposite infinite limits of the imaginary part on that arc.
For opposite signs use the chosen mark.
These oriented intervals from poles to endpoints have disjoint interiors.
The signed sum of the point masses at their endpoints minus those at their starts has Fourier coefficients \(nE_n\) for \(n>0\), with
\[
                         \sum_{n>0}|E_n|^2\le4\pi^2 .                \tag{4}
\]
Indeed \(E_n\) equals \(-2\pi i\) times the Fourier coefficient of the indicator of their union, by integration over the intervals.

There remain \(2s\) numerator roots after using the selected zeros.
Represent each remaining folded base \(w\) by the unit point mass at \(\bar w\) when \(|w|=1\), or by Poisson probability centered at \(\bar w\) when \(|w|<1\).
Its \(n\)-th Fourier coefficient is \(w^n\) for \(n>0\), by the geometric series.
Let \(\nu_+\) be the sum of these probabilities, and \(\nu_-\) the sum of the \(2s\) point masses at the marks.
We have
\[
              \nu=\nu_+-\nu_-,\qquad
              x_n=E_n+\widehat\nu(n)/n,\qquad
              \nu_+(\mathbb T)=\nu_-(\mathbb T)=2s .                 \tag{5}
\]
The marks need no symmetry under conjugation.

<a id="energy"></a>
## The exterior contribution on a terminal interval

By [C917 v104, (2)](Yin_C_G0917_v104.md#scale),
\[
 \sup_{n\le H}|r_n|\ll\mu^{a/2},\qquad B_H(r)=K+O(\mu^a),
       \qquad \sum_{H/2<n\le H}|r_n|^2\ge K/2 .                      \tag{6}
\]
For the last bound, the weighted sum up to \(\lfloor H/2\rfloor\) is at most \(HK/2\) by minimality.
Also \(|r_n|\le 2\mu e^{n\mu}\), by integrating \(e^{nt}\) from \(-u_\gamma\) to \(u_\gamma\) for each term after removing the unit phase.
For \(n\le\log(1/\mu)/(2\mu)\) this is at most \(2\sqrt\mu\), so every \(B_m\) through that cutoff is \(O(\log(1/\mu))=o(K)\).
This proves the first assertion of (2).

For any \(1\le M\le G\) let \(v^{[M]}\) be the list \(v\) restricted to \(M\le n\le H\) and zero elsewhere.
Uniformly in \(M\),
\[
                   \max_{n\le H}|(\mathcal K r^{[M]})_n|=o(1).
                                                                    \tag{7}
\]
Indeed the divisors \(l\le Y=\mu^{-2}\) in the sum cost \(O(\mu^{a/2}(1+\log Y))\).
For \(A<l\le2A\) the indices \(n/l\) are distinct within an interval \([n/(2A),n/A)\), where the squared norm of \(r\) is \(O(K)\) by (6) and minimality of \(H\).
Cauchy–Schwarz bounds the contribution by \(O(\sqrt{K/A})\).
Sum for \(A=2^jY\), \(j\ge0\), to get an additional \(O(\sqrt{K/Y})=o(1)\).
Because the deleted terms satisfy \(x_n+r_n=0\), (3) and (7) imply
\[
        |e_n|\le2|(\mathcal K x^{[M]})_n| \qquad (n\le H).           \tag{8}
\]
For a nonzero entry the estimate follows by absorbing an absolute error below \(1/2\) into the nonzero integer magnitude.

<a id="divisors"></a>
## Passing a weighted square sum through the integer exponents

For \(0\le \sigma\le 1/2-a\) use the norm
\[
           \|v\|_\sigma^2=\sum_{1\le n\le H}(n/H)^{2\sigma}|v_n|^2 .
\]
On a nonempty set \(S\) of \(t\) indices through \(H\), restricting the output of \(\mathcal K\) to \(S\), or the input of \(J\) to \(S\), gives operator norm
\[
                           O_a(t^{a/2})                              \tag{9}
\]
in this norm.
Here is the [multiplicative torus argument of C917 v88](Yin_C_G0917_v88.md#rows) with exponent strictly above one half.
After weighting and taking absolute values, a dilation by \(l\) has entry at most \(l^{-(1/2+a)}\).
Use ordinary Euclidean norm in these coordinates.
For the output restriction take the transpose, so in either case the inputs are supported on \(S\).
With independent uniform circle variables \(X_p\) for the primes \(p\le H\), let \(X(n)=\prod_p X_p^{v_p(n)}\).
For \(U=\sum_{n\in S} c_n X(n)\) we have \(\|U\|_\infty\le\sqrt t\|U\|_2\) by orthogonality and Cauchy–Schwarz.
The dominating dilation matrix or its transpose acts by multiplying by
\[
                     V=\prod_{p\le H}(1-X_p p^{-1/2-a})^{-1}
\]
or by \(\bar V\), respectively, and projecting onto the monomials \(X(n)\) with \(1\le n\le H\).
For an integer \(q\ge1/a\) the \(2q\)-norm of \(V\) is bounded in terms of \(a,q\).
In fact the individual \(2q\)-th moments equal
\(\sum_{j\ge0}\binom{j+q-1}{q-1}^2 p^{-(1+2a)j}=1+O_q(p^{-1-2a})\)
by the geometric series and orthogonality.
The product is bounded by convergence of the sum over all integers of exponent \(1+2a\).
Hölder gives \(\|UV\|_2\le\|V\|_{2q}t^{1/(2q)}\|U\|_2\), and similarly for \(\bar V\).
Taking \(q=\lceil1/a\rceil\) proves (9).

Write \(V_n^*=\widehat\nu(n)/n\) and split \(e=e'+e''\) through \(H\) according to which term on the right of (5) after restriction and application of \(\mathcal K\) has larger modulus, breaking ties arbitrarily.
By (8),
\[
             |e'_n|\le4|(\mathcal K E^{[M]})_n|,\qquad
             |e''_n|\le4|(\mathcal K (V^*)^{[M]})_n|.
\]
As in the [integer split of C909 v7](Yin_C_G0909_v7.md#integers), for either integral list \(f\) with corresponding input \(v\), if its support has size \(t>0\), then
\[
       \sqrt t\le\|f\|_0\ll_a t^{a/2}\|v\|_0,\qquad
                    \|Jf\|_\sigma\ll_a t^{a}\|v\|_\sigma.            \tag{10}
\]
The two uses of (9) in the second inequality concern the same intermediate support.
An empty support contributes zero.
In particular \(\|Je'\|_\sigma\ll_a1\) by (4).

<a id="bins"></a>
## Positive measures and the actual counts of changes

For a fixed partition into \(M\) arcs let \(p_j=\nu_+(I_j)\), \(b_j=\nu_-(I_j)=b_{M,j}\), and put
\[
               A_M=\frac1M\sum_j(p_j^2+b_j^2),\qquad
               Q_M=\frac1M\sum_j b_j^2 .
\]
For \(L\ge M\) integral we have
\[
             \sum_{|n|\le L}|\widehat\nu(n)|^2\ll L M A_M .          \tag{11}
\]
Indeed use the [Fejér kernel comparison of C933 v195](Yin_C_G0933_v195.md#arcs) with \(\mathcal F_k(z)=k^{-1}|1+\cdots+z^{k-1}|^2\).
Weight by twice the coefficients of \(\mathcal F_{2L}\), which majorize one through \(L\).
The resulting double integral is bounded above by integrating \(2\mathcal F_{2L}(z\bar w)\) against two copies of \(\nu_++\nu_-\) by nonnegativity.
For two bins at cyclic index distance \(h\) the kernel is \(O(L/(1+h^2))\), since for \(h\ge2\) the angular distance is at least \(2\pi(h-1)/M\) and the geometric sum has modulus at most \(2/|1-z\bar w|\).
For each shift the sum of products of the bin masses is at most \(\sum_j(p_j+b_j)^2\) by Cauchy–Schwarz.
Summing the kernel bound proves (11).
The same argument for \(\nu_-\) alone uses \(Q_M\) instead of \(A_M\).

On \(L\le n<2L\), (11) at \(2L\) gives squared norm of \((V^*)^{[M]}\) in the weights of (9) bounded by \(O((L/H)^{2\sigma} M A_M/L)\).
Sum over \(L=2^jM\le H\), using \(2\sigma<1\), to obtain
\[
               \|(V^*)^{[M]}\|_\sigma^2
                      \ll_a A_M(M/H)^{2\sigma}.                     \tag{12}
\]
Suppose \(M\le G\) and \(M\le H/2\).
Use \(\sigma=1/2-a\).
The support size \(t\) of \(e''\) satisfies \(t^{1-a}\ll_a A_M\) by (10) and (12) at weight zero.
On \(H/2<n\le H\), (3) gives \(r=Je'+Je''-E^{[M]}-(V^*)^{[M]}\).
By (4), (6), (10) and (12),
\[
            \sqrt K\ll_a 1+(1+t^a)\sqrt{A_M}(M/H)^{1/2-a}.
\]
Thus \(A_M\ge1\) eventually, and
\[
            A_M\gg_a K^{(1-a)/(1+a)}(H/M)^{(1-2a)(1-a)/(1+a)}
                    \ge K^{1-2a}(H/M)^{1-4a}                        \tag{13}
\]
up to a constant depending on \(a\).

It remains to charge the positive masses to actual changes of sign.
For \(M\ge2\) take \(k=\lfloor M/2\rfloor\).
Two points in the same bin have \(\mathcal F_k(z\bar w)\gg M\) by the sine formula, since their angular distance is at most \(2\pi/M\).
This also holds for \(k=1\) when \(M\le3\).
Integrate against two copies of \(\nu_+\) and use nonnegativity and the Fourier expansion to obtain
\[
 \begin{split}
        M\sum_j p_j^2
           &\ll \sum_{|n|<k}|\widehat{\nu_+}(n)|^2\\
           &\ll M^2 Q_M+\sum_{1\le n<k}n^2(|r_n|^2+|E_n|^2)
             \ll M^2(Q_M+K+1).
 \end{split}                                                         \tag{14}
\]
Indeed \(\widehat\nu(0)=0\), and \(\widehat\nu(n)=n(-r_n-E_n)\) for \(0<n<k\) by the prefix identity.
The other measure uses (11) for \(\nu_-\) alone.
In particular \(A_M\ll Q_M+K+1\).
At \(M=1\) the exact identity \(A_1=2Q_1\) holds.

For any requested \(T\le G\) choose \(M=\max(1,\lfloor T K^{-4a}\rfloor)\).
Eventually \(M\le H/2\).
If \(M\ge2\), then \(H/M\ge K^{4a}\), and the last bound of (13) is at least \(K^{1+2a-16a^2}\), whose ratio to \(K\) tends to infinity.
Thus in this case (14) implies \(Q_M\gg A_M\), as already holds for \(M=1\).
Partition comparison gives \(Q_M\ll (T/M)^2Q_T\) since an \(M\)-bin meets at most \(T/M+2\) of the \(T\)-bins and each \(T\)-bin meets at most two of the \(M\)-bins.
This works for unrelated partition origins.
As \(T/M\le2K^{4a}\), we get
\[
     Q_T\gg_a K^{1-10a}(H/T)^{1-4a}
                \ge (H/(\mu T))^{1-\epsilon}
\]
up to a constant depending on \(\epsilon\), by \(K=\mu^{-1+a}\) and \(20a=\epsilon\).
This proves (1), and \(Q_1=4s^2\) gives (2).

<a id="records"></a>
## Completions of strict records with few distinct surviving zeros

Now let \(P\) run through [shrinking strict records of degree \(d\)](Yin_C_G0933_v35.md#records).
They satisfy the preceding assumptions eventually, are irreducible and retain degree under every positive power of a root.
Write
\[
                  \Gamma=d^{-1}\log D_{2d}(P)-2\mu ,
\]
where the [Gram determinant](Yin_C_G0933_v192.md#statement) uses the \(d\) coefficient shifts from exponent zero.
The same input gives \(\mu^{-1/3}\ll\Gamma\le\log(2d)+2\mu\).

Reduce \(C/D\) to \(C_0/D_0\).
Suppose the number of distinct roots of \(C_0\) is at most \(A d\) for a fixed \(A\).
Then
\[
                   \boxed{\quad s^2\gg_A d\Gamma/\log(2d).\quad}      \tag{15}
\]
In fact every point in the numerator can supply at most one matched zero, so \(\deg C_0\le A d+2s\).
The denominator has degree \(d+\deg C_0\).
If \(s>d\) the assertion already follows from the upper bound on \(\Gamma\).
Otherwise the total unsigned degree of the two cyclotomic products is at most \((2A+5)d\).
Apply the folded version of [C933 v192, (4)](Yin_C_G0933_v192.md#statement), with the signed weights for \(D_0/C_0\), no other comparators and both auxiliaries equal to one.
For \(N=\lceil C_A d/\Gamma\rceil\le d\), with sufficiently large fixed \(C_A\), it gives
\[
             d\Gamma\ll_A\sum_{n<N}n|x_n|^2
                       \ll N+s^2\log(2d).
\]
The upper bound follows from (4)–(5) and \(|\widehat\nu(n)|\le4s\).
Since \(N=o(d\Gamma)\), this proves (15).

For the [explicit completion in C923 v1](Yin_C_G0923_v1.md#completion) take \(k=g-1\ge1\).
Every binomial used directly has order at most \(k\), and a geometric sum at \(n\le k\) uses only orders dividing \(n(\lfloor k/n\rfloor+1)\le2k\).
The [sign correction](Yin_C_G0956_v1.md#records) adds only orders dividing \(g\).
The total number of distinct roots is therefore at most \(\sum_{j\le2g}\varphi(j)\ll g^2\), regardless of all multiplicities.
Thus (15) holds for the entire range \(g\ll\sqrt d\) in this construction.
This argument uses the specific short geometric sums.

For **any minimum-degree completion** through \(k=g-1\), the [strict replacement argument of C923 v2](Yin_C_G0923_v2.md#dual) rules out every order whose unit cost exceeds \(k\) times the number of its nonzero truncated Euler coordinates.
That argument gives order \(O_\rho(k^{1+\rho})\) for each fixed \(\rho>0\).
Apply the sign correction afterwards if needed.
For each fixed \(0<\delta<1/2\), choosing \(\rho>0\) such that \((1/2-\delta)(1+\rho)\le1/2\) gives (15) throughout \(g\le d^{1/2-\delta}\).
Minimality here refers to the problem of C923 v2 before imposing the extra sign.
For \(g=1\) the empty completion qualifies directly.

<a id="defect"></a>
## The exact obstruction for multipliers of small degree

Take the original grid denominator \(D=1-z^N\), with \(c=\deg C\), \(N=d+c\) and \(P,C\) reciprocal of constant term one.
Suppose that \(P\) has no roots on the grid, as holds for every shrinking strict record.
Write \(t_j\) for the number of roots of \(P\) on the open arc between grid vertices \(j\) and \(j+1\), counted with multiplicity.
Let \(J_N(P)\) count the arcs with \(t_j\) odd.
If \(h(P)\) is the number of roots off the circle, counted with multiplicity, then
\[
        d-J_N(P)=h(P)+2\sum_j\lfloor t_j/2\rfloor,\qquad
        \boxed{\quad d-J_N(P)\le 2s\le d-J_N(P)+2c.\quad}             \tag{16}
\]
The first equality follows by counting roots.
For the inequalities, cancel \(u\) grid vertices using \(C\).
Deleting each vertex merges two adjacent arcs and decreases the count of odd arcs for \(P\) by zero or two.
There remain \(d+c-u\ge d\) poles.
Inserting the \(c-u\) remaining zeros of \(C\) changes the odd count by at most \(c-u\), since each lies in one of the enlarged arcs.
This includes any copies left at a deleted vertex.
For the resulting numerator the odd count is exactly \(d+c-u-2s\).
Indeed, on a pole interval the imaginary part has opposite limiting signs precisely for equal signs of the principal coefficients, since \(c_\zeta/(1-e^{it})=i c_\zeta/t+O(1)\) near the pole.
Each zero of odd multiplicity reverses the sign and each zero of even multiplicity preserves it.
Thus \(J_N(P)-2u-(c-u)\le d+c-u-2s\le J_N(P)+(c-u)\), proving (16).

For strict records write \(B=\sqrt{d\Gamma/\log(2d)}\).
Given \(c=o(B)\), a bound \(s=o(B)\) is equivalent to \(d-J_{d+c}(P)=o(B)\), independently of the choice of reciprocal cyclotomic multiplier of degree \(c\).
In fact there is an absolute \(\kappa>0\) such that eventually
\[
              d-J_{d+c}(P)\gg B\qquad (0\le c\le\kappa B).             \tag{17}
\]
For each such mesh choose \(C=(1+z)^c\), which has at most one distinct root.
Use (15) with \(A=1\), then the upper inequality in (16), choosing \(\kappa\) smaller than half the implied lower bound for \(s/B\).
In particular any upper argument at these degrees has to control both the off-circle roots and the pairs in individual mesh intervals.

<a id="example"></a>
## A unique shortest completion with many changes of sign

There is an obstruction to deriving a small upper bound just from density, bounded measure and minimum degree.
For integers \(n\ge 2g\), \(g\ge2\), let
\[
 \begin{split}
     A(z)&=1+z+\cdots+z^{n-g},\\
     P(z)&=z^n\bigl(z^n+z^{-n}-z^{n-1}-z^{1-n}-6-A(z)A(z^{-1})\bigr).
 \end{split}
\]
This is a monic reciprocal integer polynomial of degree \(d=2n\), with constant term one and \(2(n-g)+1\) consecutive nonzero coefficients in the middle.
On the unit circle \(z^{-n}P(z)\le -2\).
Also \(|(1-z)(1-z^{-1})P(z)|\le 44\) there, using \((1-z)A(z)=1-z^{n-g+1}\).
Thus \(\log 2\le m(P)\le\log 44\), since the extra factors have measure zero.

We have \(P=1-z+O(z^g)\), so the explicit completion of C923 v1 through \(k=g-1\) is
\[
                 C=(1-z^g)/(1-z)=1+z+\cdots+z^{g-1}.
\]
Indeed only Euler coordinate one needs correction, with required exponent minus one.
This is also the unique minimum in C923 v2, since any constant-one completion must have every coefficient through \(g-1\) equal to one, and this one has degree \(g-1\).
The same statement for prescribed leading coefficients follows by reversal.
There is no sign correction.
Here \(J_N(P)=0\), so \(2s\ge d\) by (16).
When \(g\mid n\), the equality \(2s=d\) holds, since \(\gcd(g,2n+g-1)=1\) and the \(g-1\) zeros of \(C\) occupy distinct open grid intervals.
One may let \(g\) tend to infinity with \(g=o(\sqrt d)\).
The example has measure bounded away from zero and makes no claim about shrinking strict records.

<a id="limits"></a>
## What the bounds leave open

For the explicit and minimum-degree completions, (15) implies \(s/g\to\infty\) whenever \(g\le d^{1/2-\delta}\) with \(\delta>0\) fixed.
It implies \(s^2/g\to\infty\) even at \(g\asymp\sqrt d\) for the explicit completion.
The restriction \(s<g\) needed by [C956, (3)](Yin_C_G0956_v1.md#weight) thus fails throughout the former range.
The [example](#example) attains \(2s=d\) with the unique shortest completion and all its orders at most \(g\).
The [mesh estimate](#defect) identifies the additional control needed for low-degree choices on shrinking inputs.
To get a contradiction from (15) one would need a separate upper estimate \(s^2=o(d\Gamma/\log(2d))\) for some choice with \(O(d)\) distinct surviving cyclotomic zeros along a subsequence of every shrinking record sequence.
For choices with more distinct surviving zeros, (1) gives a different conditional target on actual counts of changes.
In particular this leaves open the choice of a very long prefix \(g\gg H\) and concentration of the changes below angular scale \(1/H\).

## Assessment history

### Decision local-sign-counts

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:17 |
| status | proved |
| reason | I accept the bounds at the stated scales after checking the weighted divisor step, the parity count and the isolated review. The example tests minimum degree at bounded positive measure and makes no assertion about the existence of shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Counts](#statement) | All cyclotomic degrees and locations of the changes on each tested scale. Degree of the reduced correction, bound (15) and two applicable ranges of completions. |
| argument | [Matching](#matching) | Signs, disjoint intervals and positive masses. |
| argument | [Crossing](#energy) | Terminal energy and uniform control of the truncated divisor transform. |
| argument | [Divisors](#divisors) | Weighted norms on a restricted set of indices and the integer split. |
| argument | [Partitions](#bins) | Fejér comparison, absorption of the positive mass and passage to the requested mesh. |
| argument | [Records](#records) | Degree of the reduced correction, bound (15) and two applicable ranges of completions. |
| argument | [Parity](#defect) | Both bounds in (16) and the uniform consequence (17). |
| argument | [Example](#example) | Unique minimum, many changes and the fixed positive measure range. |
| argument | [Limits](#limits) | The additional upper bound still needed. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C956 v1](Yin_C_G0956_v1.md#signs) | Principal coefficients, grid signs and simple poles. |
| dependency | [C956 v1](Yin_C_G0956_v1.md#bounded) | Matching at equal signs. |
| dependency | [C956 v1](Yin_C_G0956_v1.md#records) | Completion and sign correction. |
| dependency | [C956 v1](Yin_C_G0956_v1.md#weight) | Range of the earlier weighted comparison. |
| dependency | [C956 v1](Yin_C_G0956_v1.md#limits) | Earlier full prefix restrictions. |
| dependency | [C917 v104](Yin_C_G0917_v104.md#scale) | First energy crossing with unit weights. |
| dependency | [C909 v7](Yin_C_G0909_v7.md#integers) | Integral Euler coordinates and splitting according to the larger contribution. |
| dependency | [C917 v88](Yin_C_G0917_v88.md#rows) | Multiplicative torus method. |
| dependency | [C933 v195](Yin_C_G0933_v195.md#arcs) | Fejér comparison on arcs. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree conditions on shrinking records. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#statement) | Gram determinant and signed comparison using folded sums. |
| dependency | [C923 v1](Yin_C_G0923_v1.md#completion) | Explicit geometric completion. |
| dependency | [C923 v2](Yin_C_G0923_v2.md#dual) | Replacement in a minimum-degree completion. |
| review | [R2449](../audits/reviews/Yin_R_G2449_v1.md#finding) | Isolated independent review of (1) through (17), the two completion ranges and the example. |

## Current assessment

[Selected decision](#decision-local-sign-counts)
