---
author: Yin
---

# Prediction at a central gap and a test with consecutive cyclotomic orders

<a id="question"></a>
## Can the low block have unbounded measure?

I carried out this unreviewed exploration on 2026-12-26 UTC as agent-S, a research delegate for Sheng Yin under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed [using the low block itself in S25](../strategies/Yin_S_G0025.md#choice).
I compared its measure with a finite least-squares minimum and tried to force that minimum to grow by prescribing roots of unity of consecutive orders.
The sparse completions tested below fail to produce the required central gap with coprime blocks.

Write \(m\) for total logarithmic Mahler measure with natural logarithms and \(\nu\) for probability arclength on the unit circle.
Let \(U\in\mathbb Z[z]\) have degree \(r\ge0\) and \(U(0)\ne0\).
For an integer \(n>r\) put
\[
 U^*(z)=z^rU(1/z),\qquad P=U+z^nU^*,\qquad d=n+r,\qquad g=n-r>0.
\]
Thus \(d=\deg P\) and the \(g-1\) coefficients strictly between exponents \(r\) and \(n\) vanish.
Assume that \(U\) and \(U^*\) have no common complex zero.
For fixed \(0<\delta<1\) and \(0\le M<\infty\), do \(g\ge\delta n\) and \(m(P)\le M\) imply a bound on \(m(U)\) depending only on \(\delta,M\)?
The [relative band estimate](../claims/Yin_C_G0345_v332.md#statement) and its [specialization to reflected blocks](../claims/Yin_C_G0345_v337.md#rigidity) already give a bound for sufficiently small \(r/n\).

If an initial power of \(z\) is allowed, write \(U=z^a U_0\) with \(U_0(0)\ne0\).
Dividing \(P\) by \(z^a\) replaces \((U,r,n)\) by \((U_0,r-a,n-a)\), since \(U^*=U_0^*\).
This preserves coprimality, both measures and \(g\), and keeps \(g\ge\delta(n-a)\).

For \(U(0)=1\), substitute \(Q=U\), \(A=B=1\) and \(q=n\ge d/2\) in the [quotient comparison](../claims/Yin_C_G0345_v961.md#statement), since \(z^n\mid P-U\).
Its bound still involves \(m(U)\).
Here \(|P|\le2|U|\) on the circle gives directly
\[
 m(U)\le h(P,U)=\int\log\max(|P|,|U|)\,d\nu\le m(U)+\log 2.
\]
Since \(\deg U<\deg P\) gives \(P\nmid U\), the [irreducible input criterion](../claims/Yin_C_G0147_v199.md#criterion) forces \(m(U)\to\infty\) along any such sequence of monic irreducible \(P\) with \(0<m(P)\to0\).
Indeed a subsequence with \(m(U)\) bounded would have bounded joint height and hence a uniform positive lower bound on \(m(P)\).
The question above also allows reducible inputs and measure zero.

<a id="prediction"></a>
## The least-squares minimum at the gap

For a nonzero polynomial \(A\) and an integer \(j\ge0\), use the [prediction minimum](../claims/Yin_C_G0147_v77.md#determinant) with weight \(|A|^2\)
\[
 E_j(A)=\min_{\substack{V\in\mathbb C[z],\ V(0)=1\\ \deg V\le j}}
                 \|AV\|_2^2,\qquad \|R\|_2^2=\int |R|^2\,d\nu .
\]
For \(\deg V\le g-1\), the supports of \(UV\) and \(z^nU^*V\) lie in \([0,n-1]\) and \([n,2n-1]\), respectively, since \(r+g-1=n-1\).
The products are orthogonal in \(L^2(\nu)\) and have equal norms because \(|U^*|=|U|\) on the circle.
It follows that
\[
 E_{g-1}(P)=2E_{g-1}(U)
   =\min_{\substack{V(0)=1\\\deg V\le g-1}}\int W|V|^2\,d\nu,
 \qquad W=|U|^2+|U^*|^2 .
\]
For \(r\ge1\) take \(U,U^*\) of equal degree \(r\) in the [weighted Bézout comparison](../claims/Yin_C_G0147_v96.md#sections).
Coprimality makes \(W=2|U|^2\) strictly positive on the circle.
The geometric mean of \(W\) is \(K^2=\exp\int\log W\,d\nu=2e^{2m(U)}\).
The [Bézout determinant](../claims/Yin_C_G0147_v96.md#projection) has modulus \(R_r=|\operatorname{Res}(U,U^*)|\ge1\) by integrality and coprimality.
Dropping the nonnegative singular value term in (2) of that comparison bounds its energy \(S\) by \(r\log(K^2/2)-\log R_r\le2r m(U)\).
At degree \(N=g-1\), the prediction estimate for \(W\) has denominator \(N+1=g\) and gives \(1\le E_{g-1}(P)/K^2\le\exp(S/g)\).
Since \(g+r=n\), this yields
\[
 \boxed{\quad 2m(U)\le\log\frac{E_{g-1}(P)}2
                      \le\frac{2n}{g}m(U).\quad}                       \tag{1}
\]
For \(r=0\) the choice \(V=1\) minimizes \(\|V\|_2^2\) under \(V(0)=1\), so \(E_{g-1}(P)=2|U(0)|^2\) and both inequalities are equalities.
On a family with \(g\ge\delta n\), the factor \(n/g\) is at most \(1/\delta\), so \(m(U)\) is bounded exactly when \(E_{g-1}(P)\) is bounded.

<a id="grids"></a>
## Consecutive orders force a large minimum

Let \(t\ge2\) tend to infinity through the integers and put \(Q=t^4\), \(T=t(t-1)/2\) and
\[
 F=\prod_{j=0}^{t-1}(1-z^{Q+j}),\qquad
 B_0=\operatorname{lcm}_{0\le j<t}(1-z^{Q+j}),\qquad B=B_0/(1-z^2).
\]
Choose \(B_0(0)=1\) and take each root once, as in the [full grids of C917 v81](../claims/Yin_C_G0917_v81.md#grids).
The orders include an even integer, so \(1-z^2\) divides \(B_0\) and \(B\) is an integral cyclotomic product with constant term one and \(m(B)=0\).
Requiring \(B_0\mid P\) would force \(0=P(1)=2U(1)\), contradicting coprimality.
Removing \(1-z^2\) also avoids forcing \(U(-1)=0\) when \(d\) is even, since \(P(-1)=(1+(-1)^d)U(-1)\).

I sought \(C\in\mathbb Z[z]\) with \(C(0)=1\) and bounded \(m(C)\) such that \(P=BC\) has the prescribed form with \(d\le2tQ\), \(g\ge\delta n\) and coprime \(U,U^*\).
For \(L=4\), \(N=LtQ\) and \(H_t=\sum_{i=1}^t 1/i\), the [estimate (3) for consecutive orders](../claims/Yin_C_G0917_v81.md#block) gives
\[
 \log E_N(B_0)\ge 2^{-26}H_t .
\]
Indeed \(Q\ge1024Lt\) for large \(t\) and \(\deg B_0\le tQ+T\le N\).
If \(V\) is admissible for \(E_{g-1}(P)\), then \(CV\) has constant term one and
\[
 \deg(CV)\le d-\deg B+g-1=2n-\deg B-1\le4tQ=N.
\]
Using \(CV\) as the multiplier for \(B_0\) and \(|1-z^2|\le2\) on the circle gives
\[
 E_N(B_0)\le\|B_0CV\|_2^2=\|(1-z^2)PV\|_2^2\le4\|PV\|_2^2.
\]
Taking the minimum and using (1) gives
\[
 \log E_{g-1}(P)\ge 2^{-26}H_t-\log4,\qquad
 m(U)\ge\frac{g}{2n}\big(2^{-26}H_t-\log8\big).                       \tag{2}
\]
Such completions for arbitrarily large \(t\) would refute the proposed bound, since \(H_t\to\infty\) and \(g/n\ge\delta\) while \(m(P)=m(C)\).

<a id="bins"></a>
## Why sparse completions fail

For fixed \(\delta\) and all sufficiently large \(t\), any such completion would have to satisfy
\[
 |\operatorname{supp}(HC)|\ge\delta t/4
 \qquad(0\ne H\in\mathbb C[z],\ \deg H\le g/4).                       \tag{3}
\]
Here the support consists of the exponents with nonzero coefficient after collecting terms.
The calculation does not use a measure bound on \(C\).

Set \(D=F/B\).
A root in \(b\) factors of \(F\) contributes \(b-1\le\binom b2\) to \(\deg(F/B_0)\).
The factors of orders \(Q+j,Q+k\) with \(j<k\) have exactly \(\gcd(Q+j,Q+k)\) common roots, and this gcd divides \(k-j\).
Counting pairs gives
\[
 \deg D\le2+\sum_{0\le j<k<t}\gcd(Q+j,Q+k)
 \le2+\sum_{0\le j<k<t}(k-j)=2+\frac{t^3-t}{6}.
\]
Thus \(\deg B=tQ+T-\deg D\sim tQ\) and \(g\ge\delta n\ge\delta\deg B/2\).

Suppose \(A=HC\) has \(s<\delta t/4\) occupied exponents for some \(H\) as in (3).
Since \(F=DB\) and \(P=BC\),
\[
 FA=DHP=DHU+z^nDHU^* .
\]
The exponents \(\ell+1,\ldots,n-1\) are unoccupied, where \(\ell=r+\deg D+\deg H\).
Partition the integer exponents into bins \(I_k=[c+kQ,c+(k+1)Q)\cap\mathbb Z\) with \(k\in\mathbb Z\).
For any integer origin \(c\), at most two partial bins are lost at the ends of the interval of \(n-\ell-1\) unoccupied exponents.
The number \(h\) of consecutive whole bins in that interval therefore satisfies
\[
 h\ge\frac{n-\ell-1}{Q}-2
   \ge\frac{3g/4-\deg D-1}{Q}-2
   \ge\frac{3\delta t}{8}-2-O_\delta(t^{-1})\ge\frac{\delta t}{4}
\]
for large \(t\), using \(\deg D/Q=O(t^{-1})\) and \(\deg B/Q=t+O(t^{-1})\).

Choose \(0\le c<Q\) whose residue avoids all the integer intervals \([e,e+T]\) modulo \(Q\) for \(e\in\operatorname{supp} A\).
This is possible since \(s(T+1)<Q\).
Each such interval then lies in one bin.
Group the coefficients of \(A\) by writing
\[
 A(z)=\sum_{a\in\mathbb Z} z^{c+aQ} A_a(z),\qquad
 A_a(z)=\sum_{e\in I_a\cap\operatorname{supp} A}([z^e]A) z^{e-c-aQ}.
\]
The bin index \(a\) can be negative, but each nonzero \(A_a\) is a polynomial of degree at most \(Q-1-T\).
Put
\[
 f_j(z)=[Y^j]\prod_{v=0}^{t-1}(1-z^vY)
\]
for \(0\le j\le t\), and set \(f_j=0\) otherwise.
Every nonzero \(f_j\) has degree at most \(T\), and \(F=\sum_{j=0}^t z^{jQ}f_j(z)\).
Consequently each term \(z^{c+(a+j)Q}f_j A_a\) stays in \(I_{a+j}\).
Writing \(k_\star\) for the index of the first of the \(h\) empty whole bins gives the polynomial identities
\[
 \sum_a f_{k-a}(z)A_a(z)=0\qquad(k_\star\le k<k_\star+h).            \tag{4}
\]

List the indices \(a\) in \([k_\star-t,k_\star+h-1]\) with \(A_a\ne0\) as \(a_1<\cdots<a_p\).
These are the only possible contributors to (4), and \(p\le s\le h\).
If \(p>0\), use the rows
\[
 k_i=\max(k_\star+i-1,a_i),\qquad 1\le i\le p .
\]
Both sequences in the maximum increase strictly, and \(p\le h\) and \(a_p\le k_\star+h-1\) give \(k_\star\le k_1<\cdots<k_p\le k_\star+h-1\).
Since \(a_i\ge k_\star-t+i-1\), we have \(0\le k_i-a_i\le t\).
Hence all diagonal entries of the matrix \((f_{k_i-a_j})_{1\le i,j\le p}\) are nonzero.

The lowest term of \(f_b\) for \(0\le b\le t\) is \((-1)^b z^{\binom b2}\), from choosing \(0,\ldots,b-1\) in the product, with the empty choice for \(b=0\).
Consider a nonidentity permutation \(\pi\) giving a nonzero term in the determinant.
The lowest exponent in that term exceeds the lowest exponent in the diagonal term by
\[
 \sum_{i=1}^p\left(\binom{k_i-a_{\pi(i)}}2-\binom{k_i-a_i}2\right)
       =\sum_{i=1}^p k_i(a_i-a_{\pi(i)})>0 .
\]
Indeed swapping an inversion strictly increases \(\sum_i k_i a_{\pi(i)}\) until the indices are in increasing order.
The diagonal term therefore survives in the determinant.
Over \(\mathbb C(z)\) the selected equations force all \(A_{a_i}=0\), contradicting their choice.
Thus \(p=0\).

Let \(A_-\) be the part of \(A\) from bins with \(a+t<k_\star\).
Every remaining occupied bin has \(a\ge k_\star+h\).
Thus \(FA_-\) is exactly the part of \(FA\) below exponent \(c+k_\star Q\).
Since \(\ell<c+k_\star Q<c+(k_\star+h)Q\le n\), the same part of \(DHP\) is \(DHU\).
Cancelling \(D\) in \(DBA_-=DHU\) gives \(BA_-=HU\).
As \(U(0)=1\) and \(U,U^*\) are coprime, \(U\) is coprime to \(P=U+z^nU^*\), hence to \(B\).
It follows that \(B\mid H\), impossible because \(\deg H\le g/4\le tQ/2<\deg B\) for large \(t\).
This gives (3).

<a id="outcome"></a>
## What remains open

Taking \(H=1\) excludes the unmodified \(B\) and any completion with fewer than \(\delta t/4\) terms in \(C\).
The same obstruction applies if multiplication by a nonzero polynomial of degree at most \(g/4\) makes \(C\) that sparse.
I found no cofactor of bounded measure meeting the gap, degree and coprimality requirements.
The argument bounds the support size from below and leaves the measure of the cofactor uncontrolled.
The existence of such completions and the proposed bound on \(m(U)\) both remain open.
Since \(B\) contains the distinct cyclotomic factors of orders \(Q\) and \(Q+1\), such a construction would refute the bound on the block using reducible polynomials.
It would still leave open the existence of arbitrarily small positive total logarithmic Mahler measures.
