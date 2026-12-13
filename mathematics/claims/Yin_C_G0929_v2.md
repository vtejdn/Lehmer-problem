---
author: Yin
---

# Powered coefficient heights and primitive triples from two squared resultants

<a id="statement"></a>
## Rational quantities from full conjugate lists

This proof draft is a project deduction developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted question](../tasks/Yin_T_G0002_v1.md#contract) and the [rational-base test in S12](../strategies/Yin_S_G0012.md#calibration-gates).
The [degree question in C929 v1](Yin_C_G0929_v1.md#degree-theorem) concerns a single lift per prime before taking norms.
Here we use the rational coefficient vectors and all ordered pairs of roots.
The reasoning below is separate from the degree theorem.

<a id="powered-coefficients"></a>
**Definition (coefficient and resultant data).**
Let \(P\) be the monic minimum of a nontorsion algebraic unit \(\alpha\) of degree \(d\).
Write \(\mu=m(P)>0\) for its [total logarithmic Mahler measure](../tasks/Yin_T_G0001_v1.md#contract), with natural logarithms.
For positive integers \(n\), primes \(p\) and positive integral \(N\), use
\[
 P_{[n]}(X)=\prod_{P(\beta)=0}(X-\beta^n),\qquad
 H_N=\max_{\substack{1\le n\le N\\0\le i\le d}}
                   |[X^i]P_{[n]}(X)|,\qquad
 D_{p,n}=\operatorname{Res}(P_{[pn]},P_{[n]}).
\]
Here \(H_N\ge1\) is the size of the largest coefficient.
All powers retain the complete original list as in [C231 v1, (7)–(8)](Yin_C_G0231_v1.md#mixed-power-resultant-identities).
Thus
\[
 m(P_{[n]})=n\mu,\qquad
 D_{p,n}=\prod_{P(\beta)=P(\gamma)=0}(\beta^{pn}-\gamma^n)
\]
where the product uses all \(d^2\) ordered pairs.
The measure identity follows by summing \(n\log^+|\beta|\) on the original list.

The following comparisons concern the use of these numbers in an integer triple.

* Along any joint sequence with \(N\mu/d\to0\), the [full coefficient bound](#height) gives \(\log H_N=o(d)\), even with power collisions.
  This includes \(N\le Cd\) for any fixed \(C>0\) along every sequence with \(\mu\to0^+\).
  For every fixed \(\eta>0\), each nonzero value of a [bounded-degree integral expression](#expressions) of subexponential coefficient length in these entries eventually has absolute value less than \(e^{\eta d}\).
* For reciprocal \(P\), \(d=2g\), the [full resultant](#square) is a positive integer square \(U_{p,n}^2\) and \(p^{g(1+v_p(n))}\mid U_{p,n}\).
  Here \(v_p(p)=1\).
  The construction uses a determinant whose size grows with the degree.
* For distinct primes and a common power the [exact primitive comparison](#radical) gives the necessary and sufficient inequality on the difference of the reduced squares for a prescribed fractional saving in the logarithm of the radical.
  On [Lehmer's polynomial](#example) at \(n=1\) and \(n=d=10\), the radical for primes two and three exceeds the largest entry.

<a id="height"></a>
## The coefficient estimate at the actual powered degrees

Let \(Q_n\) be the monic minimal polynomial of \(\alpha^n\) over \(\mathbb Q\), \(d_n=\deg Q_n\) and \(e_n=d/d_n\).
Each embedding of \(\mathbb Q(\alpha^n)\) has exactly \(e_n\) extensions to \(\mathbb Q(\alpha)\).
Consequently \(P_{[n]}=Q_n^{e_n}\in\mathbb Z[X]\) and
\[
      m(Q_n)=n\mu/e_n,\qquad h(\alpha^n)=m(Q_n)/d_n=n\mu/d
\]
in the [absolute height convention of Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Whenever \(N\mu/d\to0\), we have \(\min_{1\le n\le N}d_n\to\infty\).
Indeed, if along a subsequence some such \(d_n\le B\) for fixed \(B\), these nontorsion units would have positive heights tending to zero.
Their monic minima would have coefficients of absolute value at most \(2^B e^B\) once their heights were at most one, by expanding the product over their roots.
This is one finite list for all the selected powers of degree at most \(B\), a contradiction.

Write \(\|Q\|_{\mathbb T}=\max_{|z|=1}|Q(z)|\).
Every coefficient of a polynomial is bounded in absolute value by this maximum by integration on the circle.
Each \(Q_n\) is separable, so the [confluent determinant estimate of C345 v73](Yin_C_G0345_v73.md#determinant) gives, for \(1\le k\le d_n\),
\[
 \frac{\log\|P_{[n]}\|_{\mathbb T}}d
 =\frac{\log\|Q_n\|_{\mathbb T}}{d_n}
 \le\frac{\log(2d_n)+2m(Q_n)}{k}
               +\frac{k}{d_n}\log\frac{2e d_n}{k}.                  \tag{1}
\]
For \(0<\tau<1\) fixed take \(k=\lceil\tau d_n\rceil\).
The first term tends to zero uniformly by the two preceding bounds on degrees and heights.
The second term converges uniformly to \(\tau\log(2e/\tau)\).
Take the upper limit over the sequence after maximizing over \(1\le n\le N\), then let \(\tau\downarrow0\).
This gives \(\log H_N=o(d)\).
No estimate for a fixed minimum as \(n\to\infty\) has been made uniform in the minimum.

If all these powers preserve degree, there is also a quantitative bound.
Put \(a=(\log(2d)+2N\mu)/d\).
For \(a\to0\),
\[
                \log H_N\ll d\sqrt{a\log(2e/a)}.                      \tag{2}
\]
Indeed take \(k=\lceil d t\rceil\) in (1), with \(t=\sqrt{a/\log(2e/a)}\).
For large \(d\), \(t\le k/d\le 2t<1\), since \(a\ge\log(2d)/d\) gives \(dt\to\infty\).
The first term is at most \(a/t\) and the second at most \(2t\log(2e/t)\), giving (2).
The degree condition holds in particular at [strict records](Yin_C_G0904_v82.md#records).

<a id="expressions"></a>
## Size and prime factors of a rational projection

Let \(V_N\) list all the coefficients used in \(H_N\), and take a nonzero integral polynomial \(F\) in these entries, with total degree \(k\) and coefficient length \(\ell(F)\), the sum of absolute values of its coefficients after collection.
The polynomial and its number of variables can depend on the input.
If \(F(V_N)\ne0\), then
\[
 \sum_p v_p(F(V_N))\log p
   = \log|F(V_N)| \le \log\ell(F)+ k\log H_N.                       \tag{3}
\]
This follows term by term since \(H_N\ge1\).
In particular, under \(N\mu/d\to0\), the right side is \(o(d)\) whenever \(\log\ell(F)=o(d)\) and \(k\) stays bounded.
Under the hypotheses of (2) it also suffices to have \(k\sqrt{a\log(2e/a)}\to0\) in place of bounded \(k\).
This bounds the total logarithm of **any** selected prime-power divisors counted within their actual multiplicities.
Zero outputs cannot serve as nonzero entries of a primitive positive triple.

For a quotient of two such expressions with nonzero denominator the rational logarithmic height is at most the maximum of the two bounds, taking \(\log^+0=0\) for a zero numerator.
Indeed reduction divides the two integers by their common divisor.
The same reasoning applies to a whole projective tuple after using a common integral presentation with these bounds.
Any external denominators or additional scaling factors used to form that presentation must be accounted for there.
Even a height \(o(d)\) can grow without bound and allow a radical saving proportional to that smaller height.
In the stated regime (3) rules out a divisor with logarithm bounded below by a fixed positive multiple of \(d\).

<a id="square"></a>
## The square and the Frobenius divisor in the full resultant

Assume now that \(P\) is reciprocal.
Its inverse pairs \(x_i,x_i^{-1}\), \(1\le i\le g\), are disjoint since no root is torsion.
Set \(t_i=x_i+x_i^{-1}\).
Use \(C_0(t)=2,\ C_1(t)=t,\ C_{k+1}(t)=tC_k(t)-C_{k-1}(t)\), so \(C_k(t_i)=x_i^k+x_i^{-k}\).
Then
\[
       D_{p,n}=U_{p,n}^2,\qquad
       U_{p,n}=\left|\prod_{i,j=1}^g
                      (C_{pn}(t_i)-C_n(t_j))\right|\in\mathbb Z_{>0}.
 \tag{4}
\]
In fact for \(a=x_i^{pn}\), \(b=x_j^n\),
\[
 \prod_{u\in\{a,a^{-1}\}}(u-b)(u-b^{-1})
                  =(a+a^{-1}-b-b^{-1})^2
\]
by factoring out \(u\) from each quadratic.
The product before the absolute value in (4) is a Galois-invariant algebraic integer.
It cannot vanish, since an equality of two traces equates one of the powered roots with the other or its inverse, contradicting \(pn\mu/d\ne n\mu/d\) for the corresponding heights.
This multiplication is over all ordered pairs of original inverse pairs, including \(i=j\).
Coincident images at either power retain their multiplicities.

For \(j=v_p(n)\), [C911 v1, (3)](Yin_C_G0911_v1.md#digits) gives the coefficient congruence \(P_{[pn]}\equiv P_{[n]}\pmod{p^{j+1}}\) on full lists.
Evaluate at each root of \(P_{[n]}\), with its multiplicity.
The resulting product is \(D_{p,n}\) since reversing two degree-\(d\) arguments has sign \((-1)^{d^2}=1\).
After division by \(p^{(j+1)d}\) it is a rational algebraic integer.
Therefore
\[
       v_p(D_{p,n})\ge d(1+v_p(n)),\qquad
       v_p(U_{p,n})\ge g(1+v_p(n)).                                   \tag{5}
\]
Thus the guaranteed valuation for the square root is half the one for the full resultant.
If \(P_{[n]}\) and \(P_{[pn]}\) are replaced by their monic minima, the resultant of the minima occurs to the power \(e_n e_{pn}\) in \(D_{p,n}\), by the two embedding counts.

The Sylvester determinant in these two powered polynomials has size \(2d\), with entries bounded by \(H_{pn}\).
For the determinant convention see [C926 v13](Yin_C_G0926_v13.md#comparison).
For monic inputs, division of the second block of rows by the first polynomial leaves multiplication by the second polynomial modulo the first, with a triangular leading block of determinant one in descending order.
This multiplication has determinant equal to the product of the values at all roots of the first polynomial.
For a root \(z\) of multiplicity \(a\), the corresponding local factor over \(\mathbb C\) has basis \(1,(X-z),\ldots,(X-z)^{a-1}\) and the multiplication matrix is triangular with constant diagonal equal to the value at \(z\).
The distinct local factors form a direct product by coprimality.
Thus determinant expansion gives
\[
      d(1+v_p(n))\log p\ \le\ \log D_{p,n}
                         \ \le\ \log((2d)!)+2d\log H_{pn}.           \tag{6}
\]
The right side is \(o(d^2)\) when \(pn\mu/d\to0\), which leaves room for (5).

<a id="primitive-triple"></a>
## Primitive reduction at two primes

**Definition (triple from two full resultants).**
Use distinct primes \(p,q\) and a common \(n\).
Put \(G_0=\gcd(U_{p,n},U_{q,n})\).
When the two positive square roots differ, write the two quotients by \(G_0\) in increasing order as \(x<y\), and set
\[
             (A,B,C)=(x^2,y^2-x^2,y^2).
 \tag{7}
\]
For \(k\ge1\) integral write \(\operatorname{rad}(k)=\prod_{\ell\mid k,\ \ell\ {\rm prime}}\ell\), with the empty product one.
For \(0<\eta<1\) a saving of fraction \(\eta\) means
\(\log\operatorname{rad}(ABC)\le(1-\eta)\log C\).
Equal square roots give a zero difference and no such triple.

The gcd of the two squares and their difference is exactly \(G_0^2\).
Consequently (7) is a positive coprime triple with \(A+B=C\).
At each prime \(\ell\), the valuation of \(U_{p,n}/G_0\) is
\[
         \big(v_\ell(U_{p,n})-v_\ell(U_{q,n})\big)_+ ,
\]
and the reverse formula holds for \(U_{q,n}/G_0\).
Thus the separate lower bounds in (5) do not specify the surviving valuations.

<a id="radical"></a>
### Exact condition on the difference

Put \(W=y^2-x^2\).
Since \(\gcd(xy,W)=1\), we have
\[
        \operatorname{rad}(ABC)
          =\operatorname{rad}(xy)\operatorname{rad}(W).
\]
In computing the second radical the primes common to \(y-x\) and \(y+x\) count once.
The only possible common prime is two by coprimality of \(x,y\).
Rearranging the preceding equality gives
\[
 \boxed{\quad
 \log\operatorname{rad}(ABC)\le (1-\eta)\log C
 \quad\Longleftrightarrow\quad
 \frac{W}{\operatorname{rad}(W)}
   \ge \operatorname{rad}(xy)\big(1-x^2/y^2\big)y^{2\eta}.
 \quad}                                                               \tag{8}
\]
In particular, when \(x/y\) stays bounded away from one, a fixed saving requires a growing contribution from repeated prime factors of \(W\) if \(y\to\infty\), even if \(\operatorname{rad}(xy)\) stays bounded.
When \(x/y\to1\), the factor \(1-x^2/y^2\) must be retained.

One can also see a limitation of the square information alone without specifying which two entries are squares.
For any coprime positive \(a+b=c\) with \(a\le b\), set
\[
       E=\sum_{\ell\ {\rm prime}}\big(v_\ell(bc)-2\big)_+\log\ell .
\]
Termwise \(2\log\operatorname{rad}(bc)\ge\log(bc)-E\), and \(b\ge c/2\).
Adding \(\log\operatorname{rad}(a)\) to the lower bound for \(\log\operatorname{rad}(bc)\) shows that the same fractional saving requires
\[
                     E\ge 2\eta\log c+2\log\operatorname{rad}(a)-\log2.
\]
Only multiplicities beyond two in the larger entries contribute to \(E\).
For (7) one must sort the two summands if using this last necessary condition.

<a id="example"></a>
## Exact calibration at the original degree and the first power

Take \(P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\), the polynomial in [McM02, published Table 6, p. 180, row 1](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum).
The source supplies the input identification.
The [calculation of C928 v2](Yin_C_G0928_v2.md#example) gives a reciprocal unit minimum with \(0<\mu<1/6\) and every power of full degree.
Here \(m(P_{[10]})=10\mu\) even though \(P_{[10]}\) has the original degree.
The [retained verifier](../computations/programs/Yin_J_G0206/verify.py) uses [two exact algorithms](../computations/programs/Yin_J_G0206/readme.md#methods) to compute the \(20\times20\) Sylvester determinant of the degree-ten inputs and the square of the determinant on all 25 ordered trace pairs.
They agree at every \((p,n)\in\{2,3\}\times\{1,10\}\).
The [factorization checks](../computations/programs/Yin_J_G0206/readme.md#radicals) give the following exact comparison.

| \(n\) | \(G_0\) | \((x,y)\) | \(\operatorname{rad}(ABC)\) | \(C\) |
| --- | ---: | --- | ---: | ---: |
| 1 | 1 | \((32,243)\) | 69630 | 59049 |
| 10 | 49 | \((625368064,4371897964221)\) | 420019552458419291860784274372415775787330 | 19113491809559724196136841 |

At \(n=1\) both roots are pure prime powers, yet the difference contributes the primes \(5,11,211\).
At \(n=10\) the common divisor removed from the squares is \(49^2\).
The [four square roots and complete prime lists](../computations/programs/Yin_J_G0206/readme.md#results) show that both equivalent inequalities in (8) fail for every \(0<\eta<1\) at both indices.
These finite computations by the same delegate supply only this calibration.

<a id="controls"></a>
## Denominators and cyclotomic padding

For the first [S12 comparison](../strategies/Yin_S_G0012.md#calibration-gates) take a monic reciprocal rational input \(P\) of least coefficient denominator \(q^J\), \(q\) prime and \(J\ge1\).
The [full-vector calculation of C928 v2](Yin_C_G0928_v2.md#denominator) gives least denominator \(q^{Jn}\) for \(P_{[n]}\).
Indeed the maximum coefficient modulus over a splitting field at \(q\) is multiplicative by reduction after scaling each factor to maximum one.
For \(P_{[n]}\) it is the product of \(\max(1,|\beta|_q^n)\) over the roots, the \(n\)-th power of \(q^J\), and no other prime occurs.
The primitive integral polynomial \(q^{Jn}P_{[n]}\) therefore has total logarithmic measure
\[
                 n\left(J\log q+\sum_{P(\beta)=0}\log^+|\beta|\right).
\]
This covers arbitrary denominator primes and powers, including primes used for the resultants.
For \(n\asymp d\) the leading coefficient alone has logarithm at least a positive constant times \(d\).
This test takes a maximum over the full list.
At the original reciprocal degree \(2g\) it reads all \(g\) free coefficients if the power one is included.
The [rank comparison of C910 v16](Yin_C_G0910_v16.md#filters) allows a hidden denominator on deficient linear data even after nonlinear operations on those data.
The [simultaneous large resultants of C910 v6](Yin_C_G0910_v6.md#range) also prevent inferring integrality just from archimedean lower bounds on a long list of such products.

For the second comparison take a fixed nontorsion reciprocal unit minimum \(P_0\) of degree \(d_0\) and \(P=P_0\Phi_l\) for primes \(l\to\infty\).
The total logarithmic measure remains \(m(P_0)\), while \(d=d_0+l-1\).
At \(n=l\) we have
\[
               P_{[l]}(X)=P_{0,[l]}(X)(X-1)^{l-1}.
\]
The value of \(P_{0,[l]}\) at \(-1\) is a nonzero integer.
Hence \(H_l\ge 2^{l-1}/(d+1)\), and \(D_{p,l}=0\) for every \(p\) by the common root one.
More generally any cyclotomic factor of order coprime to \(p\) gives common powered roots at \(n\) and \(pn\), since powering by \(p\) permutes the original primitive roots of that order.
The factor \(X-1\) has degree one for every \(l\), so the argument using a single nontorsion orbit of growing powered degree does not apply.
The example is a fixed positive-measure control.
Its formula for \(P_{[l]}\) would hold equally with a varying nontorsion seed.
It illustrates the multiplicities lost by replacing a full list with its distinct values.

<a id="limits"></a>
## Conditional implication and remaining arithmetic question

The comparison with [Ope26m, 11 December 2026 preprint, Appendix A, Theorem A.1, pp. 96–98](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001) uses only the following conditional input.
For every fixed sufficiently small rational \(\varepsilon>0\), beyond a threshold depending only on \(\varepsilon\), positive coprime integer triples \(a+b=c\) satisfy \(c\le\operatorname{rad}(abc)^{1+\varepsilon}\).
The cited project inspection covers the statement and parameter summary, without an audit of the full proof.
None of (1)–(8) or the computation assumes this input.

Suppose that from every shrinking sequence of reciprocal strict records one could select a subsequence and at each selected record choose primes and an exponent giving (7), with \(y\to\infty\) and the right-hand inequality of (8) holding for one fixed \(0<\eta<1\) throughout that subsequence.
Choose a rational \(\varepsilon>0\) small enough that \((1+\varepsilon)(1-\eta)<1\).
The conditional input would then give \(C\le C^{(1+\varepsilon)(1-\eta)}<C\) eventually.
A failure of the unrestricted gap would supply such shrinking records by the [strict-record reduction](Yin_C_G0901_v80.md#records) and [Smyth's nonreciprocal bound as reported in Smy08, §5.1, (15)](../audits/literature/Smy08/Yin_U002.md#smy08-u002).
All rational entries and their primitive reduction must be fixed before any auxiliary certificate prime in a proposed proof of the conditional input.
The selection of a growing primitive height and a fixed saving in (8) is unproved.
The valuation floors in (5) precede the gcd reduction and give no estimate of the required difference.
The unrestricted problem remains unresolved.

## Assessment history

### Decision complete-resultant-triples

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:12 |
| status | proved |
| reason | The complete resultants are squares, but the valuation floor before primitive reduction does not bound the radical of the remaining difference. The two exact comparisons both fail the proposed saving. The implication using the integer triple bound is conditional on that bound and on producing triples of the specified size and quality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complete powers](#statement) | (1)–(8), coefficients, divisibility, primitive height, controls and conditional statement. |
| argument | [Data](#powered-coefficients) | Full multiplicities, conventions and definitions. |
| argument | [Heights](#height) | Range of powers, actual degrees and uniform estimates. |
| argument | [Projection](#expressions) | Costs for expressions in the powered coefficients. |
| argument | [Squares](#square) | Folded resultant, sign and prime powers. |
| argument | [Triple](#primitive-triple) | Gcd reduction and surviving valuations. |
| argument | [Radical](#radical) | Exact equivalence after primitive reduction. |
| argument | [Sample](#example) | Two exponents and four full resultants on the degree-ten input. |
| argument | [Controls](#controls) | Denominator and torsion tests. |
| argument | [Conditional conclusion](#limits) | Required asymptotic selection and explicit premise only. |
| dependency | [Coefficient estimate](Yin_C_G0345_v73.md#determinant) | Circle estimate on distinct conjugates of powered minima. |
| dependency | [Power preservation](Yin_C_G0904_v82.md#records) | Strict-record degrees. |
| dependency | [Power congruence](Yin_C_G0911_v1.md#digits) | (3) at full multiplicity. |
| dependency | [Lehmer polynomial](Yin_C_G0928_v2.md#example) | Trace lift, degree and strict measure cap. |
| dependency | [Denominator](Yin_C_G0928_v2.md#denominator) | Exact least denominator on the full list. |
| dependency | [Strict records](Yin_C_G0901_v80.md#records) | Selection under failure of the gap. |
| dependency | [Smyth](../audits/literature/Smy08/Yin_U002.md#smy08-u002) | Reciprocal reduction. |
| dependency | [Conditional integer bound](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001) | Appendix A Theorem A.1 solely as a hypothesis in the last implication. |
| support | [J206 entrance](../computations/programs/Yin_J_G0206/readme.md) | R1688 checked this record with the heading “Reproduction” after the explicit reproduction anchor. Only that heading was disambiguated. |
| support | [Two methods](../computations/programs/Yin_J_G0206/readme.md#methods) | Trace and full determinant calculations. |
| support | [Radicals](../computations/programs/Yin_J_G0206/readme.md#radicals) | Trial division after removing the gcd. |
| support | [Values](../computations/programs/Yin_J_G0206/readme.md#results) | All four resultants and both primitive tests. |
| support | [Native code](../computations/programs/Yin_J_G0206/verify.py) | Entire program at the R1688 digest, also replayed by the coordinating agent. |
| review | [R1688](../audits/reviews/Yin_R_G1688_v1.md#finding) | Independent whole proof, arithmetic and code, both examples and limits on source applicability. |

## Current assessment

[Selected decision](#decision-complete-resultant-triples)
