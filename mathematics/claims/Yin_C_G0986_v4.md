---
author: Yin
---

# How long must a bounded word be for prime power divisibility to exclude it?

On 29 December 2026 UTC I investigated [the length question in S62](../strategies/Yin_S_G0062.md#comparison) in draft D219 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I tested the arithmetic of a single word by combining its subsequences along arithmetic progressions.
The same sample may occur in several parts of the determinant.
We determine the cost of treating those occurrences independently on the upper bound side.

<a id="question"></a>
## The length and the comparison

Take [the recurrence in C986 v1](Yin_C_G0986_v1.md#count) with \(P\in\mathbb Z[z]\) monic, irreducible and reciprocal of degree \(d\ge2\), with \(P(0)=1\) and positive total logarithmic Mahler measure \(\mu=m(P)\).
Write \(P=\sum_{j=0}^d p_j z^j\), \(\Delta=|\operatorname{disc}P|\) and \(\delta=\Delta^{1/d}\).
Use natural logarithms.
For a root \(\alpha\) suppose also that every positive integral power has degree \(d\), as on [strict records of small positive measure](Yin_C_G0933_v35.md#records).
Consider a nonzero word \(u\in\mathbb Z^N\) with \(N\ge d\) and
\[
  \sum_{j=0}^d p_j u_{i+j}=0\quad(0\le i<N-d),\qquad
  U=\max_{0\le i<N}|u_i|\le d^2 .
\]
The end coefficients give a unique integral continuation in both directions.
Our target is a uniform upper bound \(N=O(d\log d)\).

The [determinants below](#identity) use all \(d\) translates at each chosen positive step and allow arbitrary positive multiplicities, row positions and offsets.
They contain the [prime power divisibility of C147 v280](Yin_C_G0147_v280.md#proof) with the full valuation of the smaller exponent.
For the [precise comparison using this divisibility alone](#threshold), the least length at which some determinant excludes a word is
\[
       (2+o(1))\,d\,\frac{(\log d)^4}{(\log\log d)^3}.                    \tag{1}
\]
This gives an upper bound for the length of actual words under the power hypothesis.
Sharpness in (1) refers only to the comparison.
The proof permits the exact maximum determinant for independently bounded samples, even if an estimate by column norms would be wasteful.
The length budget depends on the largest exponent, whereas the [measure comparison in C147 v280](Yin_C_G0147_v280.md#statement) charges a weighted sum of exponents.

There is also a limit when using [all the actual factors](#factors) coming from \(P\), including the resultants away from prime power ratios.
If we use only the lower bound one for the absolute value of the original Hankel determinant, exclusion by this stronger comparison requires
\[
                   \frac{\mu(N-1)}d>\frac32\log d+\log\delta-\log 2.       \tag{2}
\]
In particular, when \(\mu\to0\) the comparison cannot exclude length \(C d\log d\) for any fixed \(C\).
A [Salem example](#example) attains order \(d\log d\) with absolute Hankel determinant one.

<a id="identity"></a>
## A determinant of samples from the same recurrence

Let \(m=(m_n)_{n\ge1}\) be a nonzero finitely supported list of nonnegative integers and put
\[
   s=\sum_n m_n,\qquad q=\sum_n m_n^2,\qquad M=\max\{n:m_n>0\},
   \qquad K=ds .
\]
Products and choices indexed by \(n\) below use the support.
Take \(K\) distinct nonnegative times \(J\) starting at zero, with \(L=\max J\).
For each \(n\) choose a set \(B_n\) of \(d\) distinct nonnegative offsets satisfying \(nL+\max B_n<N\).
The \(K\) rows and \(K\) columns of the matrix \(A\) are
\[
      A_{t,(n,b,j)}=\binom tj u_{nt+b},\qquad
      t\in J,\quad b\in B_n,\quad 0\le j<m_n .
\]
The smallest possible length for these multiplicities is \(M(K-1)+d\).
It is attained on \(J=\{0,\ldots,K-1\}\) and \(B_n=\{0,\ldots,d-1\}\).

Write \(P_n\) for the minimal polynomial of \(\alpha^n\) and \(I_n=[\mathbb Z[\alpha]:\mathbb Z[\alpha^n]]\).
Let \(D_J\) be the absolute determinant of the coefficient rows of \(z^t\bmod\prod_n P_n^{m_n}\), \(t\in J\), in the ascending power basis.
Define \(D(B_n)\) likewise using \(z^b\bmod P\) for \(b\in B_n\).
Both are integers by monicity, and both equal one on the initial consecutive sets.
Put
\[
             H=|\det(u_{a+b})_{0\le a,b<d}|.
\]
Then \(H\) is a positive integer and
\[
 \begin{aligned}
 |\det A|^2&=H^{2s}\mathcal F,\\
 \mathcal F&=
 D_J^2\,\Delta^{q-s}
 \prod_n D(B_n)^{2m_n} I_n^{2m_n^2}
 \prod_{a<n}|\operatorname{Res}(P_a,P_n)|^{2m_a m_n}.
 \end{aligned}                                                         \tag{3}
\]

Indeed, for the distinct roots \(\alpha_i\) of \(P\), write \(u_t=\sum_i c_i\alpha_i^t\) by solving for the first \(d\) terms and using the recurrence.
The coefficients are permuted with the roots by every automorphism of the splitting field.
Transitivity and the nonzero word therefore give \(c_i\ne0\) for all \(i\).
Factoring the Hankel matrix through the ordinary Vandermonde gives \(H=\Delta|\prod_i c_i|\).

Consider the matrix \(X\) with columns \(\binom tj(\alpha_i^n)^t\) on the same times, indexed by \(n,i,j\).
Its determinant is multiplied in absolute value by \(D_J\) when the initial consecutive times are replaced by \(J\).
Indeed the columns evaluate divided derivatives at \(\alpha_i^n\) multiplied by \((\alpha_i^n)^j\), so reduction modulo \(\prod_n P_n^{m_n}\) leaves the entries unchanged.
The initial determinant is nonzero since the lists are simple and disjoint by the degree hypothesis and the distinct measures \(n\mu\).
The factors \((\alpha_i^n)^j\) have joint absolute product one.
By the [confluent determinant formula](Yin_C_G0230_v1.md#direct-confluent-vandermonde) and the [power index identity](Yin_C_G0231_v1.md#powered-order-index), the initial determinant squared in modulus is
\[
        \Delta^q\prod_n I_n^{2m_n^2}
        \prod_{a<n}|\operatorname{Res}(P_a,P_n)|^{2m_a m_n}.
\]
For each \(n,j\), passing from \(X\) to \(A\) combines the \(d\) columns by the matrix \((c_i\alpha_i^b)_{1\le i\le d,\ b\in B_n}\).
Its absolute determinant is \((H/\Delta)\sqrt{\Delta}\,D(B_n)\) by reduction modulo \(P\).
Multiplying over the \(s\) choices proves (3).

For a nonzero determinant we may therefore use
\[
       \log|\det A|^2\ge 2d E(m),\qquad
       E(m)=\sum_{a,p,j\ge1}m_a m_{ap^j}(1+v_p(a))\log p,                \tag{4}
\]
where \(p\) ranges only over primes.
The [valuation bound of C147 v252, (7)](Yin_C_G0147_v252.md#proof) applies to the tower starting at \(\alpha^{a/p^{v_p(a)}}\), as in [C147 v280](Yin_C_G0147_v280.md#proof).
The other factors in (3) have absolute value at least one.
For nonconsecutive sets the determinant can be zero, in which case we use no exclusion.

<a id="independent"></a>
## The exact price of allowing independent samples

Replace \(u_{nt+b}\) in \(A\) by a real number \(x_{t,n,b}\in[-1,1]\), common to every \(j\) in the group \((n,b)\).
Different triples are unrestricted even if they refer to the same entry of \(u\).
Let \(B(J,m)\) be the maximum absolute determinant over these arrays.
The labels of the \(d\) offsets at each level do not affect it.
The bound \(|\det A|\le U^K B(J,m)\) uses precisely this relaxation.
The maximum is attained on signs by linearity in each row, so imposing integrality at the bound \(U=d^2\) costs nothing further in this relaxation.

Uniformly in all the choices,
\[
 \log B(J,m)^2\ \ge\ d q(\log d-O(1)),\qquad
 \log B(\{0,\ldots,K-1\},m)^2\ \le\ d q(\log d+\log s+O(1)).             \tag{5}
\]
For the lower bound choose independent unbiased signs for the triples.
Expand the determinant by assigning a set \(I_g\) of \(k_g=m_n\) rows to each labeled group \(g=(n,b)\), partitioning \(J\).
The sign monomials from distinct assignments are orthogonal since at least one row has changed groups.
For a set \(I=\{t_1<\cdots<t_k\}\) the coefficient contributed by a group is, up to sign,
\[
             V(I)=\frac{\prod_{i<j}(t_j-t_i)}{\prod_{j=0}^{k-1}j!}
\]
by the leading coefficients of the binomial polynomials.
Thus the expected squared determinant is the sum over partitions of \(\prod_g V(I_g)^2\).

In a uniform random partition each group receives a uniform subset of its prescribed size.
For two distinct uniform times the expected logarithm of their absolute distance is at least \(\log K-4\).
Indeed times at ranks differing by \(h\) have distance at least \(h\), and
\[
  \frac{2}{K(K-1)}\sum_{h=1}^{K-1}(K-h)\log(K/h)
      \le\frac{2K}{K-1}\le4
\]
by \(\sum_{h=1}^K\log(K/h)\le K\) from integration.
Consequently \(\mathbb E\log V(I_g)^2\ge k_g(k_g-1)(\log(K/k_g)-4)\), using \(\prod_{j<k}j!\le k^{k(k-1)/2}\).
The number of partitions is \(K!/\prod_g k_g!\), with logarithm at least \(\sum_g k_g\log(K/k_g)-K\).
Apply the arithmetic and geometric mean inequality to the sum over partitions and use \(K/k_g\ge d\) and \(\sum_g k_g^2=dq\).
This gives the first inequality of (5).

For the upper bound project each group away from the previous groups.
The squared volume of that group before projection is bounded by the Gram determinant of the binomial columns, since each row was multiplied by a scalar of absolute value at most one.
On consecutive times the [block estimate of C147 v280, (3)](Yin_C_G0147_v280.md#proof) bounds its logarithm by \(k_g^2\log(K/k_g)+O(k_g^2)\), since \(k_g\le K/2\).
Multiplying the bounds gives the second inequality of (5).

<a id="factors"></a>
## What the actual resultants can force

Equation (3) and the upper bound just proved give
\[
 U\ge H^{1/d}
       \left(\frac{\sqrt{\mathcal F}}{B(J,m)}\right)^{1/K}.
\]
Even before estimating \(H\), the entire factor supplied by the polynomial satisfies
\[
 \left(\frac{\sqrt{\mathcal F}}{B(J,m)}\right)^{1/K}
       \le \frac{2\sqrt d}{\delta}\exp\left(\frac{\mu(N-1)}d\right).      \tag{6}
\]
For consecutive offsets at each step replace \(\sqrt d/\delta\) by \(1/\sqrt\delta\).

To see this, in \(X\) divide each group at \((n,i)\) by \(\max(1,|\alpha_i|)^{nL}\).
The resulting entries are binomial columns multiplied within each group by complex numbers of modulus at most one.
Expanding each row into its real and imaginary parts gives \(2^K\) terms, each bounded in modulus by \(B(J,m)\).
Restoring the factors yields
\[
        |\det X|\le 2^K B(J,m)\exp\left(\mu\sum_n m_n nL\right).
\]
The absolute determinant of \((\alpha_i^b)_{i,b}\) is at most \(d^{d/2}\exp(\mu\max B_n)\) by row norms.
For consecutive offsets its modulus is exactly \(\sqrt\Delta\), since the common shift contributes the norm of a unit.
Use the column changes in [the proof of (3)](#identity), cancel \(H^s\) and use \(nL+\max B_n\le N-1\) to obtain (6).

In particular, setting \(H\ge1\) and retaining all of \(\mathcal F\) can contradict \(U\le d^2\) only under (2).
For consecutive offsets the necessary inequality is \(\mu(N-1)/d>2\log d+\tfrac12\log\delta-\log 2\).
If using a lower bound for \(H\) as well, add its logarithm divided by \(d\) to the left side in each necessary inequality.
These restrictions use the exact maximum for independent samples and survive any row weighting in a bound valid for that whole class.

<a id="optimization"></a>
## Prime powers under a length budget

For real \(T\to\infty\) one has
\[
       \sup_{Ms\le T}\frac{2E(m)}{q+4s}
          \ \sim\ \left(\frac{T(\log T)^3}{128}\right)^{1/4}.             \tag{7}
\]
Here the multiplicities are integers.
We adapt the [separation by smaller endpoints in C147 v279](Yin_C_G0147_v279.md#parents) to the constraint on the largest exponent.
Use \(\pi(y)\sim y/\log y\) and \(\sum_{p\le y}\log p\sim y\) from [Ked07, Theorem 4 at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz).
For the second asymptotic the prime powers of exponent at least two contribute \(O(\sqrt y\log^2 y)\) to the von Mangoldt sum.

Count only edges \(a\to ap^j\) with both endpoints in the support, with weight \((1+v_p(a))\log p\le\log M\).
If the largest sums of incoming and outgoing weights in an edge set are \(D_-\) and \(D_+\), its contribution to \(E\) is at most \(q\sqrt{D_-D_+}\) by Cauchy–Schwarz on the edges.
At each endpoint \(n\), there are at most \(\log_2 n\) incoming edges, by counting prime powers dividing \(n\).
When \(M>T^{3/4}\), there are at most \(s\le T^{1/4}\) outgoing edges at each vertex.
The quotient in (7) is then \(O(T^{1/8}(\log T)^{3/2})\), negligible on the proposed scale.

For \(M\le T^{3/4}\) first keep only edges with \(p\le\sqrt M\).
Each vertex has at most \(\sqrt M\log_2 M\) such outgoing edges.
Their contribution divided by \(q\) is \(O(M^{1/4}(\log(2M))^2)\), again negligible.
All remaining edges have \(j=1\), \(a<\sqrt M<p\) and weight \(\log p\).
Each larger endpoint \(ap\) occurs on just one such edge, since it cannot have two prime divisors exceeding \(\sqrt M\).
No smaller endpoint is a larger endpoint.

For the remaining edges let \(S_a=\sum_{p>\sqrt M} m_{ap}\) for each smaller endpoint, \(S=\sum_a S_a\), \(Y^2=\sum_a S_a^2\) and \(X_0^2=\sum_a m_a^2\) on those smaller endpoints, with \(X_0,Y\ge0\).
If there are no edges there is nothing to bound.
Otherwise their contribution \(E_*\) satisfies
\[
  E_*\le(\log M)X_0Y,\qquad
  q+4s\ge X_0^2+Y^2/\pi(M)+4S .
\]
Indeed each group has at most \(\pi(M)\) larger endpoints and we may use the sum of their squared weights as well as that of the smaller endpoints.
Since \(Y\le S\le T/M\), it follows that
\[
 \frac{2E_*}{q+4s}
   \le \frac{(\log M)Y}{\sqrt{Y^2/\pi(M)+4S}}
   \le \frac{\log M}{\sqrt{1/\pi(M)+4M/T}} .                            \tag{8}
\]
For fixed \(\epsilon>0\), \(M>T^{1/2+\epsilon}\) gives a negligible bound from \(4M/T\).
For \(M\to\infty\) with \(M\le T^{1/2+\epsilon}\), the arithmetic and geometric mean inequality bounds (8) by
\[
       (1+o(1))\,\tfrac12 T^{1/4}(\log M)^{3/4}.
\]
Bounded \(M\) gives a bounded quotient.
Sending \(\epsilon\) to zero proves the upper bound in (7).

For the reverse inequality fix \(0<\eta<1\), put \(y=(1-\eta)\sqrt{T\log T/8}\), \(r=\pi(y)\), and take
\[
          m_1=\lfloor\sqrt{32r}\rfloor,\qquad m_p=4\quad (p\le y)
\]
with zero multiplicity elsewhere.
Then \(Ms\le y(4r+m_1)\sim(1-\eta)^2T\).
The numerator is \(8m_1\sum_{p\le y}\log p\), and \(q+4s\sim64r\).
The quotient is asymptotic to \(\sqrt{y\log y/2}\), or \(\sqrt{1-\eta}\) times the right side of (7).
Sending \(\eta\) to zero proves (7).

<a id="threshold"></a>
## The first length excluded by the universal divisibility

The comparison for (1) asks whether some nonzero determinant with all samples in the word satisfies
\[
             2d E(m)>4ds\log d+\log B(J,m)^2.                             \tag{9}
\]
Indeed (4) and \(|\det A|\le U^{ds} B(J,m)\) then contradict \(U\le d^2\).
Existence of a nonzero determinant is automatic for the consecutive initial times and offsets.
We use no information on the remaining factors of (3) beyond their being nonzero integers.

Write \(T=N/d\).
Feasibility requires \(M(ds-1)+d\le N\), hence \(Ms\le T/(1-1/d)\).
For \(T\sim\lambda(\log d)^4/(\log\log d)^3\) with \(\lambda>0\) fixed, the right side of (7) for this last budget is asymptotic to \((\lambda/2)^{1/4}\log d\).
By the first bound of (5), (9) requires \(2E(m)/(q+4s)>\log d-O(1)\).
This is impossible for \(\lambda<2\).
For \(\lambda>2\) take the construction in (7) with \(T=N/d\) and fixed \(\eta\) so small that \(\sqrt{1-\eta}(\lambda/2)^{1/4}>1\).
The fixed slack ensures \(M(ds-1)+d\le N\) for large \(d\).
Use the consecutive initial sets and the second bound of (5), with \(\log s=O(\log\log d)\), to obtain (9).
Since an admissible test remains available at every longer length, this proves (1).

<a id="example"></a>
## A long word with unimodular Hankel matrix

On [the Salem progression in C986 v1](Yin_C_G0986_v1.md#salem), let \(n\equiv9\bmod120\) tend to infinity and put
\[
   f=z^3-z-1,\qquad h=1-z^2-z^3,\qquad P=z^n f+h,\qquad d=n+3.
\]
The [factorization](Yin_C_G0248_v1.md#excess-three-family) and [congruence exclusions](Yin_C_G0248_v1.md#family-cyclotomic-factors) there give the required hypotheses and a positive limiting measure.
Choose \(r=\lfloor2\log d/\log 3\rfloor\) and take the first \(N=nr\) coefficients of \(h^r/P\).
The numerator has degree below \(d\) for large \(n\), so reciprocity and \(P(0)=1\) give the required integral recurrence, starting with one.
In the [finite expansion from C986 v1, (5)](Yin_C_G0986_v1.md#failure),
\[
       \frac{h^r}{P}\equiv\sum_{j=0}^{r-1}(-z^n f)^j h^{r-1-j}
                         \pmod {z^{nr}},
\]
each term lies in its own block since \(3(r-1)<n\).
The sum of the absolute values of its coefficients is at most \(3^{r-1}\), hence \(U\le d^2\) and \(N\sim(2/\log3)d\log d\).

For any numerator \(Q\) of degree below \(d\), the partial fraction coefficients for \(Q/P=\sum_i c_i/(1-\alpha_i z)\) are
\[
        c_i=\frac{Q(\alpha_i^{-1})}
                   {\prod_{j\ne i}(1-\alpha_j/\alpha_i)} .
\]
The product of the denominators has modulus \(\Delta\), since the roots are units with joint product one.
By inversion symmetry and the formula for \(H\) in [the determinant calculation](#identity), this gives \(H=|\operatorname{Res}(P,Q)|\).
For every root \(\beta\) of \(h\) one has \(P(\beta)=-\beta^{n+1}(\beta+1)\) since \(f+h=-z(z+1)\).
The products of the \(\beta\) and of the \(\beta+1\) both have modulus one by \(h(0)=h(-1)=1\) and the unit leading coefficient.
Thus \(|\operatorname{Res}(P,h)|=1\) and \(H=1\) for \(Q=h^r\).

<a id="scope"></a>
## What remains

The argument leaves open a bound of order \(d\log d\) for a single word.
The example tests that scale on polynomials of positive limiting measure and makes no assertion about shrinking records.
On those records (6) isolates the additional information needed for this determinant method.
One possibility would be to force a much larger \(H\) from a longer interval.
Another would be to bound the determinant subject to the equalities \(x_{t,n,b}=x_{t',n',b'}\) whenever \(nt+b=n't'+b'\), or to retain further recurrence equations in that bound.
The independent signs in (5) need not obey those equalities.

## Assessment history

### Decision sampling

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:16 |
| status | proved |
| reason | I accept the identity and the precise threshold for comparison (9) with independently bounded samples, the limitation even with the actual polynomial factors, and the long Salem example. The comparison gives an upper bound on actual lengths. Its sharpness makes no optimality claim for those lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C986 v4 question](#question) | Full hypotheses, uniform bound, sharp comparison and necessary condition. |
| argument | [C986 v4 identity](#identity) | Every admissible multiplicity, time and offset choice, (3) and (4). |
| argument | [C986 v4 independent samples](#independent) | Exact relaxation, sign maximum and both bounds in (5). |
| argument | [C986 v4 factors](#factors) | Full polynomial contribution, consecutive offsets, Hankel and weighting qualifications. |
| argument | [C986 v4 optimization](#optimization) | Uniform upper bound and matching integer construction in (7) and (8). |
| argument | [C986 v4 threshold](#threshold) | Feasibility and both sides of the threshold for (9). |
| argument | [C986 v4 example](#example) | Progression, word, length and exact Hankel determinant. |
| argument | [C986 v4 scope](#scope) | Limits on the word and shrinking-record conclusions. |
| dependency | [C986 v1 recurrence](Yin_C_G0986_v1.md#count) | Coefficients and integral continuation only. |
| dependency | [C933 v35 records](Yin_C_G0933_v35.md#records) | Strict minima, reciprocity at small measure and degree preservation. |
| support | [C147 v280 comparison](Yin_C_G0147_v280.md#statement) | Weighted exponent cost and valuation convention only. |
| dependency | [C147 v280 proof](Yin_C_G0147_v280.md#proof) | Prime power specialization and uniform Gram upper estimate (3). |
| dependency | [C230 v1 determinant](Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized derivative formula for arbitrary distinct nodes. |
| dependency | [C231 v1 index](Yin_C_G0231_v1.md#powered-order-index) | Full degree and discriminant ratio in (1)–(3). |
| dependency | [C147 v252 proof](Yin_C_G0147_v252.md#proof) | Local depths through valuation estimate (7). |
| support | [C147 v279 groups](Yin_C_G0147_v279.md#parents) | Comparison of disjoint groups by smaller endpoints only. |
| dependency | [Ked07 Theorem 4](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count and von Mangoldt sum at modulus one. |
| dependency | [C986 v1 Salem family](Yin_C_G0986_v1.md#salem) | Congruence class, powers and limiting measure. |
| dependency | [C986 v1 expansion](Yin_C_G0986_v1.md#failure) | Finite identity (5) specialized to numerator multiplier one. |
| dependency | [C248 v1 factorization](Yin_C_G0248_v1.md#excess-three-family) | Salem factor, circle argument and exterior root. |
| dependency | [C248 v1 exclusions](Yin_C_G0248_v1.md#family-cyclotomic-factors) | Cyclotomic possibilities on the odd progression. |
| review | [R2722](../audits/reviews/Yin_R_G2722_v1.md#finding) | Independent review of the determinants, constants, optimization and Salem example. |

## Current assessment

[Selected decision](#decision-sampling)
