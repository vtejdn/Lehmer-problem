---
author: Yin
---

# Dyadic resultants obstruct descent of the trace factor

<a id="origin"></a>
## Testing more than a single argument

I developed this test in draft D128 as a research delegate for Sheng Yin on 29 December 2026 UTC for [the trace construction](../strategies/Yin_S_G0050.md#trace) under [the individual Lehmer Task](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The main agent proposed testing the dyadic resultants, supplied the first root and power sum approximations and suggested using inversion to improve the precision.
The argument below derives the required estimates and uses the binary digits of the length of the product to show that some resultant differs from one.
This excludes the proposed descent for every positive product length below half the field size when \(q\ge64\).
It leaves other choices of the parent or of the selected roots open.

<a id="statement"></a>
## A uniform obstruction

Use [the selection of C964 v1](Yin_C_G0964_v1.md#statement) with
\[
 q=2^r,\qquad r\ge6,\qquad k\ge4\ \text{even},\qquad 1\le b<q/2.
\]
Then \(s=b(b+1)/2\) satisfies \(4s<q^{k-1}-2\).
In particular, the reciprocal polynomial
\[
 F(X)=X^D B(X^{-q})+B(X^q),\qquad
 D=q^k-1,\qquad B(U)=\prod_{j=1}^b(1-2U^j)
\]
has the monic factor \(Q\) over \(\mathbb Z_2\) selected by the trace-zero condition of C964 v1.
For at least one \(a\in\{1,\ldots,r-1\}\) we have
\[
                     R_a=\operatorname{Res}(Q,1+X^{2^a})\ne1.             \tag{1}
\]
Consequently \(Q\notin\mathbb Q[X]\).
This includes \(k=q^2,\ b=\lfloor q/r\rfloor\) and, eventually, every choice of positive \(b=o(q)\) with even \(k\ge4\).

Indeed if \(Q\) descends, both factors have integer coefficients by [C964 v1](Yin_C_G0964_v1.md#integers).
Put \(n=2^a\).
For \(\zeta^n=-1\) we have \(\zeta^q=1\) and \(F(\zeta)=(-1)^b(1+\zeta^{-1})\), so the resultant of \(F\) with \(1+X^n\) equals \(2\).
Then \(R_a\) is a positive integer by pairing conjugate values of \(Q\), and is odd because \(Q\bmod2\) does not vanish at one.
Thus all these resultants would be one.

<a id="moments"></a>
## Comparing power sums over two sets of roots of unity

Use the [complete ring and simple lifts](Yin_C_G0964_v2.md#roots) with residue field \(\mathbb F_{q^k}\) and \(v_2(2)=1\).
We need only that construction, independent of the recurrence and the finite calculation at one.
Write \(T\subset\mu_D\) for the roots of unity reducing to the selected residue roots, and put \(M=q-1\).
By [the trace formula and symmetries of C964 v1](Yin_C_G0964_v1.md#lift), squaring and inversion permute \(T\) and \(1\notin T\).
For any integer \(e\) and \(1\le p\le r\) we have
\[
 \sum_{t\in T}t^e\equiv\sum_{t\in\mu_M\setminus\{1\}}t^e\pmod{2^p}
                  \qquad\text{if } |e|2^{p-1}<q^2-1.                  \tag{2}
\]
Inversion reduces the claim to \(e\ge0\), and the cardinalities differ by \(q^{k-1}-q\), a multiple of \(2^p\).

To prove (2) for \(e>0\), reverse formula (4) of C964 v1.
For \(d=q^{k-1}-2\) the resulting polynomial in characteristic two satisfies
\[
 X^dQ_0(1/X)=\sum_{i=0}^{k-1} X^{q^i-1}(1+X)^{q^{k-1}-q^i}
 \equiv \frac{1}{1+X}+\frac{X^{q-1}}{(1+X)^q}
 =\frac{1+X^{q-1}}{(1+X)^{q+1}}\pmod {X^{q^2-1}} .
\]
Choose an integral lift \(H(X)\) of the reversed polynomial, of degree \(d\) and constant one, agreeing with \((1-X^M)/(1-X)^{q+1}\) through degree \(q^2-2\).
Since the reductions of the roots are simple, \(H=\prod_{t\in T}(1-\alpha_t X)\) with \(\alpha_t\equiv t\bmod 2\).
At \(j=e2^{p-1}\), logarithmic differentiation gives
\[
 \sum_{t\in T} \alpha_t^j=[X^j]\frac{-XH'(X)}{H(X)}
                      = M\mathbf 1_{M\mid j}-(q+1).
\]
Repeated squaring gives \(\alpha_t^j\equiv t^j\bmod 2^p\).
Now use the squaring permutation and the oddness of \(M\) to obtain (2).

<a id="linear"></a>
## The first-order formula for a dyadic resultant

For \(t\in T\) denote the root of \(Q\) reducing to \(t\bmod2\) by \(-u_t\).
The equation of \(F\) gives
\[
 u_t=u_t^{q^k}g(u_t^q),\qquad g(z)=B(z^{-1})/B(z).
\]
Since \(u_t/t\in1+2\mathcal O\), where \(\mathcal O\) is the complete ring above, we have
\(u_t^{q^k}\equiv t\bmod 2^{rk+1}\) and \(u_t^q\equiv t^q\bmod 2^{r+1}\).
The nonconstant coefficients of \(B\) are even, whence
\[
                   u_t/t\equiv g(t^q)\pmod {2^{r+2}}.                  \tag{3}
\]
Write \(\log\) for the 2-adic logarithm on \(1+2\mathcal O\).
Its series converges there, and the formal product identity gives additivity.
In particular \(\log(-1)=0\).
Define
\[
 P=q/n,\qquad L(z)=\log g(z),\qquad c(z)=\frac{z}{1+z},\qquad
 W_a=\frac{\log R_a}{nM}.
\]
The denominator \(1+t^n\) is a unit for each \(t\in T\), since \(t^n\bmod 2\) is a selected residue root distinct from one.
Also \(\prod_{t\in T}(1+t^n)=1\) by writing each factor as \((1-t^{2n})/(1-t^n)\) and using the squaring permutation.
Thus \(R_a\) is the product over \(t\in T\) of
\[
               \frac{1+u_t^n}{1+t^n}=1+c(t^n)(x_t-1),
                  \qquad x_t=(u_t/t)^n\equiv1\bmod 2^{a+1}.
\]

The difference \(E_t=\log(1+c(t^n)(x_t-1))-c(t^n)\log x_t\) belongs to \(2^{2a+1}\mathcal O\), since the linear terms cancel and \(j(a+1)-v_2(j)\ge 2a+1\) for \(j\ge2\).
Inversion sends \(u_t\) to \(u_t^{-1}\) by reciprocity and uniqueness, so it sends \(x_t\) to \(x_t^{-1}\) and \(c(t^n)\) to \(1-c(t^n)\).
The first logarithm then loses \(\log x_t\), giving \(E_{t^{-1}}=E_t\).
All inversion pairs are distinct, hence their sum of errors is divisible by \(2^{2a+2}\).
By (3), \((\log x_t)/n=\log(u_t/t)\equiv L(t^q)\bmod 2^{r+2}\), since the ratio of the two arguments belongs to \(1+2^{r+2}\mathcal O\).
Dividing by \(nM\) and replacing \(t^n\) by \(t\) in the sum gives
\[
                   W_a\equiv \frac1M\sum_{t\in T}c(t)L(t^P)
                                   \pmod {2^{a+2}}.                   \tag{4}
\]

Put \(w_\ell=2^\ell/\ell\) and define
\[
 \sigma_a(m)=
 \begin{cases}
  (-1)^{\lfloor Pm/M\rfloor},& M\nmid m,\\
  0,& M\mid m .
 \end{cases}
\]
For \(h\in\{3,4,5,7\}\) and \(h\le a+2\) we claim
\[
 W_a\equiv\sum_{\ell\in I_h}w_\ell\sum_{j=1}^b
                         \bigl(\sigma_a(\ell j)-1\bigr)\pmod {2^h},     \tag{5}
\]
where \(I_h=\{\ell\ge1:v_2(w_\ell)<h\}\) is given by
\[
 I_3=\{1,2,4\},\qquad I_4=I_5=\{1,2,3,4\},\qquad I_7=\{1,2,3,4,5,6,8\}.
\]
These lists follow from \(v_2(w_\ell)=\ell-v_2(\ell)\).
For \(\ell\ge10\) the bound \(\ell-\lfloor\log_2\ell\rfloor\ge7\) suffices.

To see (5), expand \(L(z)=-\sum_{\ell\ge1}w_\ell\sum_{j=1}^b(z^{-\ell j}-z^{\ell j})\).
For \(m=\ell j\) the function
\[
 c(z)(z^{-Pm}-z^{Pm})=z^{1-Pm}\sum_{i=0}^{2Pm-1}(-z)^i
\]
is a Laurent polynomial vanishing at one.
For every \(\ell\in I_h\) put \(p=h-v_2(w_\ell)\).
We have \(1\le p\le6\le r\), and \(\ell\le 2^{v_2(w_\ell)}\) on the displayed lists.
Each exponent \(e\) of this polynomial satisfies
\[
 |e|2^{p-1}\le P\ell b\,2^{p-1}\le (q/n)b\,2^{h-1}
                           \le 2qb<q^2-1 .
\]
Thus (2) permits replacing \(T\) by \(\mu_M\) term by term in (4) modulo \(2^h\), including the point one since each polynomial vanishes there.
Averaging over \(\mu_M\) keeps precisely the exponents divisible by \(M\).
The constant coefficient is \(-1\) since \(P\) is even, and the coefficient at \(iM\) in the support is \(-(-1)^i\).
For \(M\nmid m\) the indices run symmetrically from \(-\lfloor Pm/M\rfloor\) to \(\lfloor Pm/M\rfloor\), giving the average \(-\sigma_a(m)\).
For \(M\mid m\) the average is zero by pointwise vanishing.
The minus sign in the expansion of \(L\) cancels the minus sign of this average.
Finally \(\sum_{\ell\ge1}w_\ell=-\log(-1)=0\), so we may subtract one from each \(\sigma_a(\ell j)\) as in (5).

<a id="digits"></a>
## The constraints on the binary digits

Suppose \(R_a=1\) for all \(1\le a<r\), so that every \(W_a=0\).
For \(i\ge0\) put
\[
 \epsilon_i(m)=\lfloor m/2^i\rfloor\bmod 2\ \in\{0,1\},\qquad
 S_i=\sum_{j=1}^b\epsilon_i(j).
\]
Since the digits alternate in blocks of \(2^i\) terms, we have
\[
                        S_i\equiv(b+1)\epsilon_i(b)\pmod {2^i}.        \tag{6}
\]
Here one can start the sum at \(j=0\) without changing it.

For \(\ell=1,2,4\) and \(1\le j\le b\), the sign \(\sigma_a(\ell j)\) always equals \((-1)^{\lfloor\ell j/n\rfloor}\).
Indeed \(M\nmid\ell j\) and \(P\ell j/M\) differs from \(\ell j/n\) by the positive quantity \(\ell j/(nM)\).
This is smaller than the distance to the next strictly larger integer, which is at least \(\gcd(\ell,n)/n\) since \(j<M/2\) and \(n\ge2\).

Take \(h=3\) in (5).
The term \(\ell=4\) disappears, so
\[
                         S_a+S_{a-1}\equiv0\pmod2\qquad(1\le a<r).
\]
If \(b\) is even, (6) for \(a\ge2\) forces all digits \(\epsilon_1(b),\ldots,\epsilon_{r-1}(b)\) equal.
The last is zero because \(b<q/2\), contradicting \(b>0\) even.
If \(b\) is odd, \(S_1\) is even by (6) and \(S_0=(b+1)/2\).
The case \(a=1\) therefore gives \(b\equiv3\bmod4\).

Take \(h=4\) in (5) with \(a=2,3\).
For \(\ell=3\), only \(3j=M\) can contribute, since \(3b<2M\) and the other signs differ from one by an even number.
Writing \(C=\mathbf1_{3\mid M,\ M\le3b}\) gives
\[
                  0\equiv -4(S_a+S_{a-1})-8S_{a-2}-(8/3)C\pmod {16}.
\]
With \(a=3\), (6) gives \(S_3,S_2\equiv0\bmod4\) and \(S_1\equiv0\bmod2\), so \(C=0\).
With \(a=2\), \(S_0=S_1=(b+1)/2\) since \(4\mid b+1\), and the congruence now forces
\[
                               b\equiv7\pmod8.                         \tag{7}
\]

<a id="high"></a>
## Two adjacent levels and the last short product

For \(a\ge4\), (6) and (7) imply \(8\mid S_a,S_{a-1}\) and \(4\mid S_{a-2}\).
Thus in (5) with \(h=5\) only the term \(\ell=3\) can contribute.
Whenever \(\sigma_a(3j)=(-1)^{\lfloor3j/n\rfloor}\) for all \(1\le j\le b\), this gives
\[
                              \sum_{j=1}^b\epsilon_a(3j)\equiv0\pmod2.  \tag{8}
\]
The sign identity holds when \(3b<M\) since \(P(3j)/M=3j/n+3j/(nM)\).
It also holds at \(a=r-1\) under the condition \(C=0\) proved above.
Indeed \(M=2n-1\), \(3j\le 3n-3\) and \(3j\ne M\) by \(C=0\).
For \(3j>M\), both floors are then two.

For odd \(b\) and \(n=2^a\), \(a\ge4\), we have
\[
 \sum_{j=1}^b\epsilon_a(3j)
 \equiv \epsilon_a(b)+\mathbf1_{\{b\bmod n\ \ge n\tau_a\}}\pmod2,
 \qquad
 \tau_a=\begin{cases}2/3,& a\ \text{even},\\ 1/3,& a\ \text{odd}.\end{cases}    \tag{9}
\]
Indeed the left side has the same parity as \(\sum_{j=1}^b\lfloor3j/n\rfloor\).
Each threshold \(\lceil un/3\rceil\le b\), \(u=1,2,\ldots\), contributes \(b+1-\lceil un/3\rceil\) to this sum, which is odd precisely at odd thresholds.
In every block of length \(n\) the thresholds have offsets \(\lceil n/3\rceil,\lceil2n/3\rceil,n\).
Only the offset \(\lceil n\tau_a\rceil\) is odd, by reducing \(2^a\) modulo six.
This proves (9).

At \(a=r-1\) we have \(b<n\), so (8) and (9) first give \(b<n\tau_a\le q/3\).
Since \(C=0\), this implies \(3b<M\), and (8) holds at every \(4\le a<r\).
If \(b\ge16\), write \(i=\lfloor\log_2 b\rfloor\).
Both \(a=i+1\) and \(a=i\) are available.
At \(a=i+1\), we have \(2^i\le b<2^{i+1}\), so (8) and (9) force \(i+1\) even and \(b<2^{i+2}/3\).
At \(a=i\), the digit is one and \(i\) is odd, giving \(b-2^i\ge2^i/3\), a contradiction.
The value \(b=15\) fails (8) at \(a=4\), leaving only \(b=7\).

Finally take \(a=5,\ h=7\) and \(b=7\).
For every \(\ell\in I_7\) we have \(\ell j\le56<M\), hence \(\sigma_5(\ell j)=(-1)^{\lfloor\ell j/32\rfloor}\).
All signs are positive for \(\ell\le4\), while \(\ell=5,6,8\) give respectively \(1,2,4\) negative signs.
Since \(-2w_\ell\equiv64\bmod128\) for each of these last three indices, (5) gives \(W_5\equiv64\bmod128\).
This final contradiction proves (1).

## Assessment history

### Decision dyadic

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:57 |
| status | proved |
| reason | I accept the exclusion of this trace selection for the full range in (1). The paired errors permit the low digit tests and the two upper levels impose incompatible thresholds, with the remaining short product excluded separately. The argument does not depend on the finite calculation at one. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Testing other integral resultants of the local factor. |
| statement | [Obstruction](#statement) | Every indicated product length and even extension degree, necessity of all the identities and failure of rational descent. |
| argument | [Power sums](#moments) | Lifting the low coefficients and the range of (2). |
| argument | [Linear term](#linear) | Paired logarithms, all precision losses and the finite sign formula (5). |
| argument | [Digits](#digits) | The two smallest precisions, the multiple of the odd period and the restriction modulo eight. |
| argument | [Upper digits](#high) | The two adjacent levels, the top boundary and the two small cases. |
| dependency | [Selection](Yin_C_G0964_v1.md#statement) | Definition and parameters of the local lift. |
| dependency | [Integrality](Yin_C_G0964_v1.md#integers) | Both monic factors under rational descent. |
| dependency | [Ring](Yin_C_G0964_v2.md#roots) | Simple individual lifts and operations on them. |
| dependency | [Trace identity](Yin_C_G0964_v1.md#lift) | Symmetries, the reversed polynomial and the residue of the factor. |
| review | [R2562](../audits/reviews/Yin_R_G2562_v1.md#finding) | Isolated independent review of the resultant necessity, precision, sign formula, all digits and endpoint cases. |

## Current assessment

[Selected decision](#decision-dyadic)
