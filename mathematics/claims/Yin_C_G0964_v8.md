---
author: Yin
---

# Two adjacent levels detect a failure beyond the individual dyadic congruences

<a id="origin"></a>
## Can the simultaneously corrected sets descend?

I developed this test for Sheng Yin on 29 December 2026 UTC in [S50](../strategies/Yin_S_G0050.md#tests) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [nonconsecutive construction](Yin_C_G0964_v7.md#statement) meets the individual resultant congruences even through the additional levels from a common power of two in the indices.
I will show that every choice in that construction fails rational descent.
The test groups consecutive resultants before taking their logarithms.
At two adjacent levels the quadratic terms can be cancelled even when their individual values depend on the unspecified choices of indices.

<a id="statement"></a>
## A joint valuation

Take \(q=2^r\) with \(r\ge6\), even \(k\ge4\), \(D=q^k-1\) and a nonempty set of integers \(J\subseteq[1,B_0]\).
Put
\[
 s=\sum_{j\in J}j,\qquad
 B(z)=\prod_{j\in J}(1-2z^j),\qquad F(X)=X^D B(X^{-q})+B(X^q).
\]
Let \(Q\) be the [monic trace lift](Yin_C_G0964_v1.md#lift) of degree \(q^{k-1}-2\) in \(F\) and put
\(R_b=\operatorname{Res}(Q,1+X^{2^b})\) for \(1\le b<r\).
The conditions below imply \(B_0<q\), so \(4s\le2q(q+1)<q^{k-1}-2\) and the [same construction](Yin_C_G0964_v7.md#statement) applies since the reduction is \(X^D+1\).

Take integers \(3\le a<r\) and \(U\ge3\) satisfying
\[
 4s<2^U,\qquad U\le\min(3a-2,r+a),\qquad
 4UB_0<q-1,\qquad 2^{U-2a+2}B_0<q.                                  \tag{1}
\]
Suppose the multiset of residues of \(J\) modulo \(2^a\) is invariant under negation.
Impose two further conditions for all \(j,j'\in J\) and \(1\le l,l'\le2U\), with repetitions allowed.
\[
 \begin{split}
     &2^{a-1}\nmid lj,\\
     &2^{a-1}\mid lj\pm l'j'\quad\Longrightarrow\quad
                          2^a\mid lj\pm l'j'                         \tag{2}
 \end{split}
\]
for each choice of sign.
Then
\[
 \boxed{\quad v_2\left(R_{a-1}^2\prod_{b=a}^{r-1}R_b-1\right)
                       =2+v_2(s)<U.\quad}                           \tag{3}
\]
Thus \(Q\notin\mathbb Q[X]\).
Indeed descent would force all these resultants to equal one by [the argument at primitive roots of unity](Yin_C_G0964_v3.md#statement), which uses only \(B(1)=\pm1\), monicity and the prescribed reduction.

In the notation of [the corrected sets](Yin_C_G0964_v7.md#pairs) one may take \(a=15n,\ U=31n+2\).
Consequently those sets simultaneously pass all the congruences of C964 v7 and fail the necessary exact equalities, uniformly for the indicated even \(k\).

<a id="grouping"></a>
## Combining successive resultants

Use the [complete ring and simple lifts](Yin_C_G0964_v2.md#roots), writing \(T\subset\mu_D\) for the lifts of the selected residues and \(-u_t\) for the corresponding roots of \(Q\).
In particular \(t\not\equiv1\bmod2\).
Squaring permutes \(T\).
For \(1\le b\le r\) set
\[
 V_b=\prod_{t\in T}\frac{1-u_t^{2^b}}{1-t^{2^b}}.
\]
Repeated squaring gives \(V_b\equiv1\bmod 2^{b+1}\).
Also \(\prod_{t\in T}(1+t^{2^b})=1\) by the squaring permutation.
It follows that \(R_b=V_{b+1}/V_b\), and hence
\[
    \log\left(R_{a-1}^2\prod_{b=a}^{r-1}R_b\right)
                   = \log V_r+\log V_a-2\log V_{a-1}.                \tag{4}
\]
Throughout the proof \(\log\) denotes the 2-adic logarithm.

We evaluate \(V_b\) at just \(b=a-1,a,r\).
For such a level let \(m=2^b,\ P=q/m,\ M=q-1\), and write
\[
 \begin{aligned}
  c(t)&=\frac{t}{1-t},& h(t)&=\frac{t}{(1-t)^2},\\
  w_l&=2^l/l,& f_l(z)&=\sum_{j\in J}(z^{-lj}-z^{lj}),\\
  L(z)&=-\sum_{l=1}^{2U}w_l f_l(z).
 \end{aligned}
\]
Here \(L\) truncates the logarithm of \(B(z^{-1})/B(z)\) modulo \(2^U\) at units \(z\).
Indeed \(v_l=v_2(w_l)=l-v_2(l)\ge l/2\), and \(l\le2^{v_l}\) by checking \(l\le3\) and using \(l^2\le2^l\) thereafter.
We have
\[
 L(1)=0,\qquad L'(1)=2s\sum_{l=1}^{2U}l w_l\equiv-4s\pmod{2^U},
 \qquad \sum_{l=1}^{2U}w_l\equiv0\pmod{2^U},                          \tag{5}
\]
by the geometric series and \(-\log(-1)=0\).

The [lift formula](Yin_C_G0964_v3.md#linear) uses only the even nonconstant coefficients and the root equation, so \(u_t/t\equiv B(t^{-q})/B(t^q)\bmod 2^{r+2}\).
Upon taking the \(m\)-th power the precision increases by \(b\), enough by (1).
Reindex by replacing \(t^m\) with \(t\) in the product.
The logarithm of the ratio in one term becomes, modulo \(2^U\),
\[
 \log\big(1-c(t)(\exp(mL(t^P))-1)\big)
 \equiv -m c(t)L(t^P)-\frac{m^2}{2}h(t)L(t^P)^2.                     \tag{6}
\]
Indeed \(mL(t^P)\) is divisible by \(2^{b+1}\), and exponential and logarithm are formal inverses on differences divisible by four by formal differentiation and convergence.
For \(i\ge3\) the terms of either series in an input divisible by \(2^{b+1}\) have valuation at least \(ib+1\), using \(v_2(i!)\le i-1\) from summing the counts of multiples of powers of two.
Thus the discarded terms are divisible by \(2^{3b+1}\), sufficient by (1), and the quadratic coefficient uses \(c+c^2=h\).

<a id="comparison"></a>
## Changing the set of roots twice

In the sum of (6) we can replace \(T\) by \(\mu_M\setminus\{1\}\) modulo \(2^U\).
We check the precision in the [power sum comparison](Yin_C_G0964_v3.md#moments) before making any change of variable.
The factor \(f_l(t^P)\) vanishes at one, so \(c(t)f_l(t^P)\) is an integral Laurent polynomial with exponents \(e\) satisfying \(|e|\le PlB_0\).
For \(p=U-b-v_l>0\) we have \(p\le r\) by (1), and
\[
              |e|2^{p-1}\le q B_0 2^{U-2b-1}<q^2-1 .
\]
For \(h(t)f_l(t^P)f_{l'}(t^P)\) the two zeros remove the denominator and \(|e|\le P(l+l')B_0\).
Now take \(p=U-2b+1-v_l-v_{l'}\) when positive.
Again \(p\le r\), and
\[
            |e|2^{p-1}\le q B_0 2^{U-3b}<q^2-1
\]
since \(l+l'\le2^{v_l+v_{l'}}\).
In both bounds use \(b\ge a-1\) and the last condition of (1).
If \(p\le0\) the term is already zero to the required precision.

Only after this replacement put \(t=z^m\) with \(z\in\mu_M\setminus\{1\}\).
This substitution permutes the set and \(t^P=z^q=z\).
We obtain
\[
 \log V_b\equiv\sum_{z\in\mu_M\setminus\{1\}}
 \left(-m\frac{z^m L(z)}{1-z^m}
              -\frac{m^2}{2}\frac{z^m L(z)^2}{(1-z^m)^2}\right)
                                              \pmod{2^U}.             \tag{7}
\]
At \(b=r\) we have \(z^m=z\), and the quadratic part vanishes modulo \(2^U\) since \(2r+1>U\).
The Laurent polynomial \(zL(z)/(1-z)\) has exponents of absolute value below \(M\).
Its constant term is \(-|J|\sum_l w_l\), which vanishes modulo \(2^U\) by (5), and its value at one is \(-L'(1)\).
Averaging a Laurent polynomial over \(\mu_M\) selects the exponents divisible by \(M\) by a geometric sum.
Removing the value at one gives
\[
                         \log V_r\equiv4qs\pmod{2^U}.                 \tag{8}
\]

<a id="cancellation"></a>
## Comparing the quadratic terms

For \(b=a-1,a\) the symmetry modulo \(2^a\) gives \(1-z^m\mid f_l(z)\) in the integral Laurent ring for every \(l\).
In fact the two lists of exponents are identical modulo \(m\).
Thus the two summands in (7) extend to Laurent polynomials.
Their exponents have absolute values at most \(4UB_0<M\), by dividing first by \(1-z^m\) in each factor of \(L\).
The respective values at one are \(L'(1)\) and \(-L'(1)^2/2\).
The first constant term vanishes by the first condition of (2) and the expansion \(z^m/(1-z^m)=\sum_{j\ge1}z^{jm}\).
Put
\[
 E_m=[z^0]\frac{z^m L(z)^2}{(1-z^m)^2}
     =\sum_{\substack{d>0\\ m\mid d}}\frac{d}{m}[z^{-d}]L(z)^2 .
\]
Since every exponent of \(L^2\) is a signed sum of two of the frequencies in (2), we have exactly
\[
                            E_{2^{a-1}}=2E_{2^a}.
\]
Consequently (5) and (7) give, at both levels,
\[
           \log V_b\equiv 4s+8s^2-M\frac{m^2}{2}E_m\pmod{2^U}.        \tag{9}
\]
In (9) the reduction of \(L'(1)^2/2\) is valid because \(L'(1)\) and \(-4s\) are even.
The two terms involving \(E_m\) cancel in (4), leaving, by (8),
\[
 \log\left(R_{a-1}^2\prod_{b=a}^{r-1}R_b\right)
                    \equiv4s(q-1-2s)\pmod{2^U}.
\]
The last factor is odd, and \(0<4s<2^U\).
The logarithm preserves the valuation of the difference from one here, proving (3).

<a id="application"></a>
## All choices of the corrected sets

Use [the pairs in C964 v7](Yin_C_G0964_v7.md#pairs) at \(n=\lfloor r/22\rfloor\ge32\), including any of the [allowed moves](Yin_C_G0964_v7.md#moves).
Take
\[
                a=15n,\quad U=31n+2,\quad B_0=2^{19n}.
\]
There are \(8n\,2^{12n}\) entries and every entry is less than \(2^{19n+1}/(24n+1)\), so \(s<2^{31n}\).
The other bounds in (1) follow from \(r\ge22n\), since \(4U<2^{3n-1}\) and \(U-2a+2+19n=20n+4\).
The pair sums are multiples of \(2^a\) and \(v_2(j)=2n\) for each entry.
In particular \(2n+\lfloor\log_2(2U)\rfloor<a-1\), giving the first part of (2).

Each entry is within \(\Delta=2^{14n+1}\) of an integer multiple of \(2^a/(12n+1)\).
Hence \(lj\pm l'j'\) is within \(4U\Delta\) of such a multiple.
But
\[
             4U\Delta<2^{a-1}/(12n+1),
\]
since \(16(31n+2)(12n+1)<2^n\) at \(n=32\) and the left side grows by a factor less than two at each subsequent step.
Distinct members of the union of the two grids of steps \(2^{a-1}\) and \(2^a/(12n+1)\) have distance at least \(2^{a-1}/(12n+1)\).
Thus a sum or difference divisible by \(2^{a-1}\) belongs to their intersection, the multiples of \(2^a\) because \(12n+1\) is odd.
This proves (2) and the claimed exclusion.

For the sets after correction, the [sum identity in C964 v7](Yin_C_G0964_v7.md#lower) also gives \(2^{30n}\mid s\).
Thus the valuation in (3) lies between \(30n+2\) and \(31n+1\) inclusive.
The simultaneous lower bounds on the individual valuations in that construction are consistent with this finite value.

## Assessment history

### Decision adjacent

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:24 |
| status | proved |
| reason | I accept the joint obstruction because the replacement of the roots preserves enough precision at all three levels and the two quadratic coefficients use exactly the same frequencies with different scaling. This rules out the corrected choices despite their individual congruences. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Testing exact descent after simultaneous correction. |
| statement | [Joint test](#statement) | All sets satisfying the symmetry and (1)–(2), the valuation in (3), and exclusion of every choice in the corrected family. |
| argument | [Grouping](#grouping) | Telescoping the resultants and keeping errors through the quadratic contribution. |
| argument | [Power sums](#comparison) | Two changes in order, endpoint terms and the available precision. |
| argument | [Cancellation](#cancellation) | Laurent division at two levels, comparison of the constant terms and the exact valuation. |
| argument | [Application](#application) | Range, grid separation, pair sums and the interval of valuations for the corrected sets. |
| dependency | [Selection](Yin_C_G0964_v1.md#lift) | Unchanged reduction and distinguished monic factor. |
| dependency | [Ring](Yin_C_G0964_v2.md#roots) | Simple lifts and the logarithm on the relevant principal units. |
| dependency | [Integer necessity](Yin_C_G0964_v3.md#statement) | Resultants at primitive roots of unity after descent. |
| dependency | [Lifts](Yin_C_G0964_v3.md#linear) | First approximation to each individual root. |
| dependency | [Comparison](Yin_C_G0964_v3.md#moments) | Both positive and negative frequencies in the indicated range. |
| dependency | [Corrected sets](Yin_C_G0964_v7.md#statement) | Nonconsecutive parameters and the simultaneous congruences. |
| dependency | [Pairs](Yin_C_G0964_v7.md#pairs) | Size, modulus, center grids and common bound for all indices. |
| dependency | [Moves](Yin_C_G0964_v7.md#moves) | Scope of choices retaining the pairs. |
| dependency | [Weighted sum](Yin_C_G0964_v7.md#lower) | Divisibility of the total of the indices. |
| review | [R2567](../audits/reviews/Yin_R_G2567_v1.md#finding) | Isolated independent review of the precision, cancellations and application to every corrected set. |

## Current assessment

[Selected decision](#decision-adjacent)
