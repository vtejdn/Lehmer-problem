---
author: Yin
---

# What a fixed precision at one can distinguish in the trace selection

<a id="origin"></a>
## Local tests for descent

I obtained this test for Sheng Yin on 29 December 2026 UTC in [S50](../strategies/Yin_S_G0050.md#trace) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate who proposed the trace construction also suggested checking the lifts at one modulo eight.
The following reduction treats any fixed precision.
It shows why increasing that precision a fixed number of times always leaves infinitely many indices to examine by other means.

<a id="statement"></a>
## A periodic test and its limitations

Use the [trace selection](Yin_C_G0964_v1.md#statement), including \(q=2^r\), even \(k\ge4\), \(b\ge1\) and \(4s<d\).
In particular \(Q\) is the monic 2-adic factor and \(Q(1)\) must be \(1\) or \(-1\) if \(Q\) is rational.
Define, also allowing \(b=0\) in these auxiliary functions,
\[
 B_b(t,x)=\prod_{j=1}^b(1-xt^j),\qquad
 R_b(t,x)=\frac{B_b(t,x)+t B_b(t^{-1},x)}{1+t},\qquad
 \lambda_b=[t^0]\log R_b(t,2).
\]
Here \(R_b\) is a Laurent polynomial in \(t\), and the logarithm is expanded at \(1\) in the 2-adic topology.
Only finitely many terms matter modulo any power of two.

Let \(h\ge3\) and suppose
\[
               r\ge h,\qquad 2^{h-1}bq<q^2-1.                         \tag{1}
\]
Then
\[
 \log Q(1)\equiv-\lambda_b\pmod{2^h},\qquad
 Q(1)\equiv\pm1\pmod{2^h}
 \quad\Longleftrightarrow\quad \lambda_b\equiv0\pmod{2^h}.             \tag{2}
\]
For each fixed \(h\) the sequence \((\lambda_b\bmod 2^h)_{b\ge0}\) is periodic from the start.
Its least period at \(h=9\) is 1920 and exactly 60 classes per period pass (2).
For \(b=\lfloor 2^r/r\rfloor\) condition (1) holds for \(r\ge 2^{h-1}+1\).
Every fixed precision allows infinitely many such \(r\), even with \(k=q^2\).
Already at \(h=7\) this test excludes all sufficiently large \(r\) that are powers of two.
These conclusions concern the single test at one.
They give no sufficient condition for rational descent.

<a id="roots"></a>
## Lifting the individual roots

Use a complete ring \(\mathcal O\) free of finite rank over \(\mathbb Z_2\) with residue field \(E=\mathbb F_{q^k}\) modulo two.
For example take the quotient by a monic lift of the minimal polynomial of a generator of \(E^\times\).
Such a generator exists since in a finite abelian group the maximal prime power parts of element orders can be realized separately and multiplied, and \(X^n-1\) has at most \(n\) roots in a field.
A nonzero residue gives a unit by lifting an inverse and using a geometric series.
Every simple residue root of a polynomial lifts uniquely, since at each step from \(2^i\) to \(2^{i+1}\) its derivative gives an invertible linear equation for the next digit.

Let \(\mathcal T\subset\mu_D\) consist of the lifts of the [selected residue roots](Yin_C_G0964_v1.md#lift) to roots of \(t^D=1\).
This set is stable under squaring and inversion and omits \(1\).
For \(t\in\mathcal T\) write \(-u_t\) for the corresponding root of \(Q\) in \(\mathcal O\).
These roots account for \(Q\), since distinct residue roots have unit differences and \(Q\) is monic of degree \(|\mathcal T|\).
Abbreviate \(B_b(z,2)\) to \(B(z)\).
The equation \(F(-u_t)=0\) gives
\[
          u_t=u_t^{q^k}\frac{B(u_t^{-q})}{B(u_t^q)}.
\]
Repeated squaring gives \(u_t^{2^i}\equiv t^{2^i}\pmod{2^{i+1}}\).
Since \(t^{q^k}=t\) and all nonconstant coefficients of \(B\) are even, we obtain
\[
            u_t\equiv t\frac{B(t^{-q})}{B(t^q)}\pmod{2^{r+2}}.         \tag{3}
\]
Also \(\prod_{t\in\mathcal T}(1+t)=1\) by taking the ratio of the products of \(1-t^2\) and \(1-t\).
Put
\[
 R_{b,q}(t,x)=\frac{B_b(t^q,x)+t B_b(t^{-q},x)}{1+t}.
\]
Thus \(Q(1)\) is congruent modulo \(2^{r+2}\) to the product over \(\mathcal T\) of \(R_{b,q}(t,2)/B(t^q)\).

On \(1+2\mathcal O\) the logarithm series converges and takes products to sums.
The formal identity follows by differentiation and comparison at zero, and substitution of arguments with even differences from one converges by total degree.
In particular \(\log(-1)=0\).
On \(1+4\mathcal O\) the logarithm preserves the exact divisibility of the difference from one by powers of two because every later term has strictly higher divisibility.
For the odd scalar \(Q(1)\) choose the sign making it one modulo four.
This proves the equivalence in (2) as soon as the logarithmic congruence is proved.

<a id="moments"></a>
## Replacing the trace set in the logarithm

Let \(\mathcal T_0=\mu_{q-1}\setminus\{1\}\) in \(\mathcal O\), using the lifts of the nonzero elements of \(\mathbb F_q\).
For \(1\le H\le r\) and \(|a|2^{H-1}<q^2-1\) we claim
\[
            \sum_{t\in\mathcal T}t^a
          \equiv\sum_{t\in\mathcal T_0}t^a\pmod{2^H}.                 \tag{4}
\]
For \(a=0\) the difference is \(q^{k-1}-q\), and inversion reduces the other cases to \(a>0\).
Write \(G_U(z)=\prod_{t\in U}(1-zt)\).
Reversing [the trace identity (4)](Yin_C_G0964_v1.md#lift) and working modulo two through degree \(q^2-2\) gives
\[
 \begin{aligned}
 G_{\mathcal T}(z)
 &\equiv\sum_{i=0}^{k-1}z^{q^i-1}(1+z)^{q^{k-1}-q^i}\\
 &\equiv \frac1{1-z}+\frac{z^{q-1}}{1-z^q}
  =\frac{G_{\mathcal T_0}(z)}{1-z^q}.
 \end{aligned}
\]
Indeed \(G_{\mathcal T_0}(z)=(1-z^{q-1})/(1-z)\) and only the first two summands contribute.
Consequently \(G_{\mathcal T}(z)(1-z^q)/G_{\mathcal T_0}(z)\) is one modulo two in this range.
Its formal logarithm has even coefficients there by expanding in the difference from one.
Applying \(-z\,d/dz\) and taking degree \(a2^{H-1}\) therefore gives a multiple of \(2^H\).
The factor \(1-z^q\) contributes either zero or \(q\), and squaring permutes each set.
This proves (4).

For \(v\ge1\) put
\[
 H_v(t)=\frac{t^v+t^{1-v}}{1+t}
       =\sum_{i=1-v}^{v-1}(-1)^{v-1-i}t^i.
\]
Each subset \(J\subseteq\{1,\ldots,b\}\) of size \(\ell\ge1\) contributes \((-x)^\ell H_{q\sum_{j\in J}j}(t)\) to \(R_{b,q}\).
For either \(V=R_{b,q}(t,x)\) or \(V=B_b(t^q,x)\), the Laurent polynomial \(m[x^m]\log V\) is integral by \(x V'/V\), where the derivative is in \(x\).
Its exponents have absolute value at most \(mbq\).
After substitution \(x=2\) only the weights \(m\ge1\) with \(m-\nu_2(m)<h\) matter, where \(\nu_2\) denotes the exponent of two.
For each such weight use (4) with \(H=h-m+\nu_2(m)\).
Indeed \(m2^{-m+\nu_2(m)}\le1\) by checking \(m\le3\) and using \(m^2\le2^m\) for \(m\ge4\).
The required bound for (4) follows from (1), and the multiplier \(2^m/m\) restores precision \(h\).

We may therefore sum the two logarithms on \(\mathcal T_0\) instead.
There \(t^q=t\), and at the omitted point \(t=1\) the two values agree.
Summing on \(\mu_{q-1}\) now keeps only the constant terms since each contributing weight has \(mb<q-1\).
Indeed \(m\le2^{h-1}\) by the preceding inequality and \(2^{h-1}b\le q-1\) by (1).
The possible endpoint \(mb=q-1\) is excluded since equality would require \(m=2^{h-1}\), which is even.
Every nonconstant character of this cyclic group sums to zero, by multiplication by a generator whose corresponding character value differs from one by a unit.
The logarithm of \(B_b(t,x)\) has no constant Laurent coefficient.
Hence the logarithm of the product is congruent to \((q-1)\lambda_b\equiv-\lambda_b\), proving (2).

<a id="period"></a>
## A recurrence starting at zero

Let \(M=\max\{m\ge1:m-\nu_2(m)<h\}\) and put
\[
 P_M(z)=(1+z)^{\lceil M/2\rceil}\prod_{i=1}^{M}(1-z^i),
 \qquad e=\deg P_M.
\]
Write \(p_j=[z^j]P_M\).
Then
\[
               \sum_{j=0}^e p_j\lambda_{b-j}\equiv0\pmod{2^h}
               \qquad(b\ge e).                                     \tag{5}
\]

To prove this, consider the coefficient of \(x^\ell\) in \(R_b(t,-x)\).
For \(1\le\ell\le M\) it is
\[
 A_\ell(b,t)=
 \frac{1+t^{1-\ell(b+1)}}{1+t}\ t^{\ell(\ell+1)/2}
            \prod_{i=1}^\ell\frac{1-t^{b+1-i}}{1-t^i}.
\]
In fact the last power times the product equals the sum of \(t^{\sum_{j\in J}j}\) over the \(\ell\)-subsets.
Both satisfy \(E_\ell(b)=E_\ell(b-1)+t^b E_{\ell-1}(b-1)\) for \(b,\ell\ge1\), as is seen by putting the right side over the common denominator.
Both equal one for \(\ell=0\) and vanish for \(\ell>b\).
Reflecting each subset by \(j\mapsto b+1-j\) accounts for the first fraction.

It suffices to prove the exact rational recurrence for the constant term of each product of \(A_{\ell_i}\) with \(\sum_i\ell_i=m\le M\).
Indeed the logarithm at weight \(m\) is a rational combination of these products and \(m[x^m]\log R_b\) is integral.
For a product with \(a\) factors use the denominator
\[
              P(t)=(1+t)^a\prod_i\prod_{j=1}^{\ell_i}(1-t^j).
\]
Its multiplicity at one is \(m\), at \(-1\) it is at most \(m\) by \(1+\lfloor\ell/2\rfloor\le\ell\), and at a primitive root of order \(d'>2\) it is at most \(\lfloor m/d'\rfloor\).
Thus \(P\) divides \(P_M\).

Each numerator term has the form \(\pm t^{c+ub}\) for integers \(u,c\) with \(0<c<\deg P\).
In one factor the contribution to \(c\) is
\[
 \ell(\ell+1)/2+\sum_{i\in I}(1-i)+\epsilon(1-\ell),
 \qquad I\subseteq\{1,\ldots,\ell\},\quad \epsilon\in\{0,1\},
\]
between \(1\) and \(\ell(\ell+1)/2\).
Consequently \(u\ge0\) contributes zero, and otherwise we need the coefficient of index \(-ub-c\) in \(1/P(t)\).
By partial fractions its nonnegative coefficients are sums of terms polynomial in the index times powers of roots of unity.
For a pole of multiplicity \(j\) the polynomial has degree below \(j\), by the binomial series.
The extension to all integer indices by the same formulas vanishes at indices \(-\deg P+1,\ldots,-1\).
Indeed the homogeneous recurrence with polynomial \(P\) holds throughout that extension, and comparing with the power series identity successively at degrees \(\deg P-1,\ldots,1\) gives the zeros by backward solution.

The formula therefore holds at \(-ub-c\) for every \(b\ge0\).
The resulting powers in \(b\) have orders dividing the old orders and the polynomial degrees do not increase.
For a pole at a primitive root of order \(d'\), \(P_M\) has at least its multiplicity at every root of order dividing \(d'\), by the counts above.
The recurrence with polynomial \(P_M\) follows since each application of the corresponding first difference lowers the polynomial degree.
This proves (5) after weighting and reducing.
Both extreme coefficients of \(P_M\) are units, so shifting the vector of \(e\) consecutive values permutes a finite state space modulo \(2^h\).
This gives periodicity from \(b=0\).

<a id="finite"></a>
## The finite test through precision nine

For \(h=9\) we have \(M=8\) and \(e=40\).
For example \(9\le m\le15\) can be checked directly and \(m-\log_2 m\ge12\) for \(m\ge16\).
The [two exact calculations](../computations/programs/Yin_J_G0220/readme.md#run) give the following initial vector modulo 512, starting at \(b=0\).
\[
\begin{array}{rrrrrrrrrr}
0&0&112&400&176&48&0&192&224&256\\
112&112&368&432&160&384&288&288&240&176\\
208&48&288&96&352&160&16&368&272&336\\
160&160&192&160&144&208&336&80&64&224
\end{array}
\]
Applying (5) with this vector gives the [least periods and counts](../computations/programs/Yin_J_G0220/readme.md#results) at all six precisions.
For \(h=4,5,6,7,8,9\) the respective pairs of period and count are
\[
            (1,1),\ (8,4),\ (48,12),\ (96,12),\ (960,60),\ (1920,60).
\]
The entire initial vector must recur for the same sequence to repeat, and its return suffices by (5).
For \(h=7\) the passing classes modulo 96 are
\[
               0,1,6,9,15,40,55,80,86,89,94,95.
\]
For \(b=\lfloor 2^r/r\rfloor\) and \(r\ge 2^{h-1}+1\), we have \(r\ge h\) and \(2^{h-1}bq\le q^2-q^2/r<q^2-1\).
If \(r\) is a sufficiently large power of two then \(b=2^{r-\log_2 r}\) is \(32\) or \(64\) modulo 96, proving the exclusion claimed above.

<a id="indices"></a>
## Which residue classes occur along the proposed sequence?

For every positive modulus \(p_0\) and \(0\le c<p_0\), there are infinitely many \(r\) with
\[
                        \lfloor2^r/r\rfloor\equiv c\pmod{p_0}.         \tag{6}
\]
Choose \(n_0\ge\nu_2(p_0)\) large enough for an odd positive integer \(v\) with \(\lfloor 2^{n_0}/v\rfloor=c\).
For \(c=0\) take \(v>2^{n_0}\), and otherwise the interval \((2^{n_0}/(c+1),2^{n_0}/c]\) has length tending to infinity.
Take a factorial \(N_0=j!\) divisible by a period of powers of two modulo the odd part of \(p_0v\).

There are arbitrarily large \(\ell\) such that
\[
                         v2^\ell-\ell\equiv n_0\pmod{N_0}.
\]
First prescribe \(\ell\equiv-n_0\) modulo the full power of two dividing \(N_0\), intending \(\ell\) sufficiently large.
Process the odd primes \(p\mid N_0\) in increasing order and their powers \(p^i\mid N_0\) in increasing order.
The residue \(2^\ell\bmod p^i\) depends only on \(\ell\bmod (p-1)p^{i-1}\), by the order of the unit group.
These residues of \(\ell\) have already been fixed since \(p-1\) divides \(j!\) and uses smaller primes.
The condition \(\ell\equiv v2^\ell-n_0\bmod p^i\) thus fixes a compatible lift at this step.
The Chinese remainder theorem yields the asserted progression.

Now take \(r=v2^\ell\).
For large \(\ell\) we have \(2^{r-\ell}\equiv2^{n_0}\pmod{p_0v}\), including the power of two in this modulus.
Taking the floor after division by \(v\) proves (6).
In particular apply (6) to the period at any fixed precision with \(c=0\).
Since \(\lambda_0=0\), this proves the infinite survival assertion for the test at one.

## Assessment history

### Decision precision

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:56 |
| status | proved |
| reason | I accept the reduction and recurrence at every fixed precision. The initial values and cycle tests agree in separate calculations, and the arithmetic progression argument proves that the test at one alone leaves infinitely many indices at each fixed precision. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Precision in the necessary condition at one. |
| statement | [Periodic test](#statement) | All precisions satisfying (1), the periodicity and finite counts, and the two conclusions about indices. |
| argument | [Roots](#roots) | Simple lifts, logarithm and the product at one. |
| argument | [Power sums](#moments) | Reversal through the second threshold, required precision by weight and the constant term formula. |
| argument | [Recurrence](#period) | The polynomial for every fixed precision, including the initial indices. |
| argument | [Finite case](#finite) | The order, 40 initial terms, periods, counts and exclusion at powers of two. |
| argument | [Indices](#indices) | Infinite occurrence of every residue in (6) and survival at fixed precision. |
| dependency | [Selection](Yin_C_G0964_v1.md#statement) | Parameters, monic factor and necessary endpoint value. |
| dependency | [Trace polynomial](Yin_C_G0964_v1.md#lift) | Symmetries, simple roots and formula (4). |
| dependency | [Two calculations](../computations/programs/Yin_J_G0220/readme.md#run) | Exact initial values by two methods and the full period check. |
| dependency | [Cycles](../computations/programs/Yin_J_G0220/readme.md#results) | All six periods, zero counts and the classes at precision seven. |
| review | [R2561](../audits/reviews/Yin_R_G2561_v1.md#finding) | Isolated independent review including reproduction of both programs and a third calculation of the initial values and cycles. |

## Current assessment

[Selected decision](#decision-precision)
