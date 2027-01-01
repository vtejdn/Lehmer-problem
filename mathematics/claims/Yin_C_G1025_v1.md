---
author: Yin
---

# Two isolated pairs of terms in an integer multiple of a reciprocal polynomial

<a id="origin"></a>
## Using the same conjugates at both ends

On 1 January 2027 UTC I developed this test for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The short arcs in the [degree argument for products of two points](Yin_C_G1024_v5.md#tail) suggested looking at the conjugates responsible for the second moment.
Here two binomials constrain the same conjugates, and their exponents need not be comparable.
The remaining coefficients are allowed to occupy an entire interval.

<a id="statement"></a>
## A restriction on the ratio of the two differences

Use natural logarithms and the [absolute logarithmic Weil height and total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), including the leading coefficient.
Let \(\alpha\) run through nontorsion algebraic units conjugate over \(\mathbb Q\) to their inverses.
Write
\[
 d=[\mathbb Q(\alpha):\mathbb Q],\qquad h=h(\alpha),\qquad
 \mu=m(P_\alpha)=d h\longrightarrow0,\qquad
 \lambda=\max_\sigma\log|\sigma\alpha| .
\]
Here \(P_\alpha\) is the monic minimal polynomial and \(\sigma\) runs through all complex embeddings of \(\mathbb Q(\alpha)\).
Fix \(0<\delta<1/2\) and \(C>0\).
Suppose we have integer polynomials
\[
 \begin{split}
 F(X)&=a_0+a_1X^k+\sum_{\delta W\le j\le(1-\delta)W} c_jX^j
                       +b_1X^{W-l}+b_0X^W,\qquad F(\alpha)=0,\\
 &0<k,l<\delta W,\qquad a_0a_1b_0b_1\ne0,\qquad
 H=1+\log d+\log\|F\|_1\le C W h .
 \end{split}                                                        \tag{1}
\]
The exponents \(W,k,l,j\) are integers, and \(\|F\|_1\) is the sum of the absolute values of its coefficients.
There is no bound on the number of terms in the middle.
The polynomial need not be reciprocal or primitive.
Set
\[
 g=\gcd(k,l),\quad u=k/g,\quad v=l/g,\quad B=\max(u,v),
       \qquad r=-a_1/a_0,\quad s=-b_1/b_0 .
\]

On a tail of every such sequence we have
\[
  \max(k,l)\ll \mu^2 W,\qquad |r|,|s|>1,\qquad
              \boxed{\quad B=o(H^2\log(2H)).\quad}                    \tag{2}
\]
More precisely there are two alternatives.

* If \(r^v=s^u\), there is a rational \(R\) with \(r=R^u,\ s=R^v\), and \(B\le H/\log 2\).
* If \(r^v\ne s^u\), then
  \[
   W\lambda\ll H^2\log(2B),\qquad
   B\ll \mu H^2\log(2H),\qquad
   g\gg \frac{W^2}{d H^4\log^2(2H)} .                               \tag{3}
  \]
  In particular, if \(H=d^{o(1)}\), there must be at least \(d^{1-o(1)}\) distinct conjugates of modulus greater than one in this alternative.

In both cases all positive logarithmic moduli either are \(O(h)\) or differ from \(\lambda\) by at most \(\exp(-\delta W\lambda/4)\).
The number \(M\) of conjugates with logarithmic modulus at least \(\lambda/2\) satisfies
\[
                   \frac1{40d\lambda^2}\le M\le g.                   \tag{4}
\]
The constants implicit in these assertions may depend on \(C,\delta\).
In particular, for any fixed \(c>0\) the extra condition \(B\ge c H^2\log(2H)\) in (1) imposes a positive lower bound for \(\mu\) depending only on \(c,C,\delta\).

<a id="scale"></a>
## Comparing the largest modulus with the mean

The degree tends to infinity since bounded degree and bounded measure would bound all integer coefficients of the monic minima by expansion into linear factors.
For a nonzero algebraic unit of infinite order use [C855 v2, (SC16)–(SC20)](Yin_C_G0855_v2.md#raw-p-two-norm-descent) in the normalization of [C1024 v5, (8)](Yin_C_G1024_v5.md#inputs).
For \(t_\sigma=\log|\sigma\alpha|\) this gives
\[
                 \sum_\sigma t_\sigma^2\ge 1/(10d).
\]
Since inversion preserves the list, the strictly positive terms contribute at least \(1/(20d)\).
Their sum before squaring is \(\mu\), so
\[
      d\lambda\ge1/(20\mu),\qquad
      \lambda/h\ge1/(20\mu^2),\qquad h\le\lambda\le\mu .              \tag{5}
\]
Put \(L=Wh,\ T=W\lambda\).
We have
\[
                      H+\log W=o(T).                                \tag{6}
\]
Indeed \(L\ge H/C\), \(T\ge L/(20\mu^2)\), and \(\log W=\log L+\log d+\log(1/\mu)\).
This also gives \(\log(1/\lambda)=o(T)\) by (5).

<a id="isolation"></a>
## The binomials at a large embedding

Take a conjugate \(z\) with \(t=\log|z|>0\).
The equations \(F(1/z)=F(z)=0\), divided respectively by \(a_0,b_0 z^W\), give
\[
         |1-rz^{-k}|,\quad |1-sz^{-l}|\ \le\ \exp(H-\delta Wt).      \tag{7}
\]
For \(Wt\ge 4H/\delta\) each error is at most \(\exp(-3\delta Wt/4)\).
If this is below \(1/2\), the absolute logarithm of the modulus of the approximating term differs from zero by at most twice the error.
In particular
\[
     |kt-\log|r||,\quad |lt-\log|s||\ \le 2\exp(-3\delta Wt/4).
                                                                        \tag{8}
\]
At \(t=\lambda\) this applies by (6).
The errors there are \(o(\lambda)\).
Hence \(|r|,|s|>1\), and
\[
            \max(k,l)\lambda\le H+1,\qquad
            \max(k,l)/W\ll \mu^2
\]
by (1) and (5).

Take a fixed \(A_0\ge4/\delta\) large enough that \(3\delta A_0/4>3\).
For \(Wt\ge A_0 H\), (8) compared with its value at \(\lambda\) shows \(|t-\lambda|\le4e^{-3\delta A_0 H/4}=o(\lambda)\), since \(H\ge\log d\) and \(d\lambda\to\infty\).
In particular this implies \(t\ge\lambda/2\).
Using (8) again gives \(|t-\lambda|\le4e^{-3\delta T/8}\le e^{-\delta T/4}\).
All remaining positive \(t\) are at most \(A_0H/W=O(h)\).
Their total contribution to the sum of squares is \(O(dh^2)=o(1/d)\).
The other positive terms therefore contribute at least \(1/(40d)\), yielding the first inequality in (4).

<a id="count"></a>
## At most one conjugate for each of the common directions

Let \(z,z'\) be any two conjugates counted by \(M\).
Write \(w=z/z'\).
By (7) for both arguments,
\[
           |w^k-1|,\quad |w^l-1|\le8 e^{-\delta T/2}
\]
on a tail.
Choose integers \(p,q\) with \(pu+qv=1\) and \(|p|,|q|\le B+1\), by taking a residue representative of an inverse modulo \(v\) when \(v>1\), and \(p=0,q=1\) otherwise.
Then \(w^g=(w^k)^p(w^l)^q\) and
\[
                        |w^g-1|\le e^{-\delta T/3}.                 \tag{9}
\]
Indeed, for \(|x-1|\le e<1/2\), the logarithm defined near one has modulus at most \(2e\).
The exponent of the product is therefore \(O((B+1)e^{-\delta T/2})\), and \(B\le W\) permits (6).

Fix \(z'\).
Writing \(w^g\) with the same logarithm in (9) yields a \(g\)-th root of unity \(\xi\) with
\[
           w=\xi\exp(v_0/g),\qquad |v_0|\le2e^{-\delta T/3}.
\]
It suffices to show that two choices \(z_1,z_2\) giving the same \(\xi\) coincide.
In that case \(z_1/z_2=\exp(v_*)\) with \(|v_*|\le4e^{-\delta T/3}\).
Set \(D_1(X)=F(X)/(b_0X^W)-1+sX^{-l}\).
This is a finite sum of terms with negative exponents \(-j\), \(\delta W\le j\le W\), with sum of absolute coefficients at most \(\exp H\).
For \(W|v_*|=o(1)\), subtracting at the two arguments gives
\[
 \begin{split}
 |D_1(z_1)-D_1(z_2)|&\le 2W e^{H-\delta T/2}|v_*|,\\
 |s z_1^{-l}-s z_2^{-l}|&\ge l|v_*|/4 .
 \end{split}
\]
The first bound uses \(|z_2|\ge\exp(\lambda/2)\).
The second uses \(|s z_2^{-l}|\ge1/2\) from (7) and \(|\exp(-lv_*)-1|\ge l|v_*|/2\) by the Taylor series.
The two left sides are equal because \(F\) vanishes at both arguments.
By (6) the first coefficient on the right tends to zero, so \(v_*=0\).
This gives \(M\le g\), including if some power of \(\alpha\) has smaller degree.
It finishes (4).

<a id="comparison"></a>
## Rational powers and two real logarithms

At a conjugate of modulus \(\exp\lambda\), (7) also gives
\[
                |r^v s^{-u}-1|\le e^{-\delta T/2}                     \tag{10}
\]
on a tail.
In fact the powers of the conjugate cancel since \(kv=lu\), and the same logarithm estimate as in (9) applies.
The rational number \(r^v s^{-u}\) is therefore positive.
In case of equality to one put \(R=r^p s^q\) using \(pu+qv=1\) as above.
Then \(R^u=r,\ R^v=s\).
Its modulus exceeds one, so its absolute height is at least \(\log 2\).
Since \(h(r),h(s)\le H\), the first alternative follows.

Otherwise the real linear form
\[
               \Lambda=v\log|r|-u\log|s|
\]
is nonzero, including when one or both of the original targets are negative, because the ratio in (10) is positive.
Use the [Baker–Wüstholz bound as stated by Wüstholz, §5, pp. 5–6](../audits/literature/Wus02/Yin_U001.md#wus02-u001) at its checked statement scope.
The two positive rational arguments exceed one, have heights and logarithms at most \(H\), and their field has degree one.
The coefficient vector is primitive with maximum absolute entry \(B\).
Thus
\[
             -O(H^2\log(2B))\le\log|\Lambda|
                       \le\log 2-\delta T/2 .                         \tag{11}
\]
This proves \(T\ll H^2\log(2B)\).
Now (4) and the upper bound on the end differences give
\[
 B\le 40 d\lambda^2\max(k,l)\ll d\lambda H
           \ll \frac dW H^3\log(2B)
           \ll \mu H^2\log(2B),
\]
where the last step uses (1).
Since \(\mu\le1\) eventually and \(\log(2B)\ll\sqrt B\), this first gives \(B\ll H^4\), then \(\log(2B)\ll\log(2H)\).
This proves the second bound of (3).
The third follows from (4) and the bound on \(T\), with the same lower bound for \(M\).
For \(H=d^{o(1)}\), we have \(W\ge d\) by divisibility and that lower bound is \(d^{1-o(1)}\).
Together with \(\mu\to0\) the two alternatives prove (2).
For the final assertion, failure of a positive lower bound would give a sequence as in (1) with \(B/(H^2\log(2H))\ge c\), contradicting (2).

<a id="limits"></a>
## Consequences for a possible construction

In particular whenever \(H=d^{o(1)}\) every ratio \(k/l\) in (1) has reduced numerator and denominator at most \(d^{o(1)}\).
With a bounded number of conjugates outside the circle, the two rational targets must even be powers of the same rational number.
The common power case is compatible with ordinary reciprocal examples.
For \(W\ge5\) the polynomial \(X^W-2X^{W-1}-2X+1\) has the two targets equal to two and changes sign between two and three.
This checks the possibility of simultaneous cancellation in the polynomial, without asserting a sequence of small measures.

The restriction on \(B\) permits an arbitrary middle in (1).
The cost bound and the two gaps are required on one integer polynomial.
A large number of choices of middle coefficients by itself gives no nonzero end coefficients in a difference of two choices.
In particular the argument supplies no multiple satisfying (1) with a large reduced ratio on arbitrary shrinking records.
It leaves the unrestricted positive gap open.

## Assessment history

### Decision two-end-ratios

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:12 |
| status | proved |
| reason | I accept (2) through (4) and the restricted gap after R3264 and R3265. For the common directions in (9) the prior concentration puts every counted logarithmic modulus at least three quarters of the maximum on a tail, which absorbs the coefficient size in (7). The two real logarithms are used only after establishing positivity of the signed ratio. Both statements in the opening paragraph of the last section retain the hypothesis that H is subpolynomial in the degree. The middle may be arbitrary within the two gaps and cost condition. Existence of a multiple violating the restriction on a general record is unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v1](#statement) | A restriction on the two end differences, dichotomy for the rational targets and embedding counts for arbitrary integer middle coefficients under the prescribed cost and gap conditions. |
| argument | [Radial scale](#scale) | Second moment and the largest modulus. |
| argument | [Two approximations](#isolation) | Both ends at each large embedding and concentration at the same modulus. |
| argument | [Number of directions](#count) | No two distinct large conjugates map to one direction, even with possible power degree loss. |
| argument | [Two logarithms](#comparison) | Exact rational powers or the quantitative linear form bound. |
| argument | [Scope](#limits) | Additional subpolynomial condition and the missing construction. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and absolute logarithmic height. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Second moment bound at the actual degree. |
| dependency | [C1024 v5](Yin_C_G1024_v5.md#inputs) | Normalization by all embeddings. |
| dependency | [Wus02](../audits/literature/Wus02/Yin_U001.md#wus02-u001) | Baker and Wüstholz at the two positive rational arguments and primitive integer coefficients. |
| support | [C1024 v5](Yin_C_G1024_v5.md#tail) | Short arcs motivating the use of the same exceptional conjugates. |
| review | [R3264](../audits/reviews/Yin_R_G3264_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3265](../audits/reviews/Yin_R_G3265_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-end-ratios)
