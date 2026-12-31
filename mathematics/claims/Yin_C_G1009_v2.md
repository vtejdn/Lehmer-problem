---
author: Yin
---

# The cost of bounded rank multipliers for Ramanujan sums observed at coprime indices

<a id="origin"></a>
## Recovering the missing observations

I developed this project deduction on delegation for Sheng Yin on 31 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [denominator question in S71](../strategies/Yin_S_G0071.md#selected) leads to sums of complete primitive classes observed only at indices prime to a fixed integer, as in [C1004 v22, (13) and (14)](Yin_C_G1004_v22.md#patterns).
A product of binomials removes the missing indices, as in the [translation argument of C1004 v31](Yin_C_G1004_v31.md#translations).
Here each missing value is determined by an earlier observed value.
I test whether using all these values allows a multiplier with fewer frequencies, or enough cancellation after multiplication to reduce the cost of the product.

<a id="statement"></a>
## Two lower bounds and a sufficient interpolation condition

Let \(L\ge1\) be squarefree, put \(k=\omega(L)\) for its number of prime divisors and assume \(\sum_{p\mid L}1/p\le1/10\), with \(p\) always prime.
For \(j\ge1\) write \(j=j_Lj_0\), where all prime factors of \(j_L\) divide \(L\) and \((j_0,L)=1\).
Here \((a,b)\) denotes the gcd.
An exponential sum \(F_j=\sum_{\lambda\in\Lambda}f_\lambda\lambda^j\) has finite spectrum \(\Lambda\subset\mathbb C^\times\) with distinct frequencies and nonzero complex coefficients.
Write \(\operatorname{rk} F=|\Lambda|\) after collecting equal frequencies and deleting zero coefficients, with rank zero for the zero sum.
All ranks below refer to the full exponential sums, even when equality is required only on a finite interval.

Write \(c_m(j)\) for the sum of the \(j\)-th powers of the primitive \(m\)-th roots of unity and \(\varphi(m)\) for their number.
Take a finite set \(\mathcal M\) of positive integers prime to \(L\), nonzero complex weights \(a_m\) and an exponential sum \(G\) of rank \(s\).
Suppose the part of \(G\) with frequencies that are not roots of unity is nonzero at some positive index prime to \(L\).
For a positive integer \(K\) consider the agreement
\[
 Y_j=\sum_{m\in\mathcal M}a_m c_m(j),\qquad
 r=\operatorname{rk}Y=\sum_{m\in\mathcal M}\varphi(m),\qquad
 Y_j=G_j\quad(1\le j\le K,\ (j,L)=1).
 \tag{1}
\]
It is equivalent to \(Y_j=G_{j_0}\) on \(1\le j\le K\).
The product of one binomial per prime gives \(K<2^k(r+s)\).
The question is whether there are absolute \(C>0\) and \(0<\eta<1\) and finite constants \(C_L\) depending only on \(L\) such that
\[
                     K<C(2-\eta)^k r+C_Ls .
 \tag{2}
\]

**Rank of a multiplier.**
Fix positive integers \(D,T\), which may depend on \(L\).
There is a threshold \(K_0(L,D,T)\) such that for every \(K\ge K_0(L,D,T)\) the following conclusions hold.
Take \(G_j=2^j\) and any exponential sums \(W,B\) satisfying
\[
  1\le\operatorname{rk}W\le D,\qquad
  \operatorname{rk}B\le T,\qquad
  W_j2^{j_0}=B_j\quad(1\le j\le K).
 \tag{3}
\]
The frequencies and coefficients may depend on \(K\).
For each \(p\mid L\) some \(e_p\ge1\) satisfies \(W_{p^{e_p}j}=0\) for every \(j\ge1\).
In particular
\[
                       \operatorname{rk}W\ge 2^k .
 \tag{4}
\]
Equality is possible with \(D=T=2^k\).

**Rank after multiplication.**
With \(\mu\) the Möbius function set
\[
 b_d=\sum_{e\mid d}\mu(d/e)2^e,\qquad
 Y_j=\sum_{\substack{1\le d\le K\\(d,L)=1}}
               \frac{b_d}{d}\sum_{m\mid d}c_m(j).
 \tag{5}
\]
This gives (1) with \(G_j=2^j\) and all orders \(m\le K\) prime to \(L\).
There is an absolute \(c>0\) such that for every pair in (3)
\[
 \boxed{\quad cK^2\le r\le K^2,\qquad
       \operatorname{rk}(WY)\ge c\,2^k r,\qquad
       \operatorname{rk}(WY-B)\ge c\,2^k r-T .\quad}
 \tag{6}
\]
Products of sequences are taken pointwise.

**Interpolation.**
For a union \(\Lambda\) of complete primitive classes of orders prime to \(L\), consider the matrix
\[
 V_N(\Lambda,L)=
   \big(\lambda^j\big)_{\substack{1\le j\le N,\ (j,L)=1\\\lambda\in\Lambda}} .
 \tag{7}
\]
If this matrix has full column rank for every finite such \(\Lambda\) and every positive integer \(N\ge C(2-\eta)^k|\Lambda|\), uniformly in \(L\), then (2) holds with the same \(C,\eta\).
For \(k\ge1\) and every \(M>L\) prime to \(L\), the matrix with all \(M\)-th roots of unity as columns fails to have full column rank at \(N=kM\).

<a id="extension"></a>
## The values at multiples of the selected primes

I use the [powering and uniqueness formulas in C1004 v22](Yin_C_G1004_v22.md#sums) for complete primitive classes and exponential sums with nonzero frequencies.
The [earlier check in R3009](../audits/reviews/Yin_R_G3009_v1.md#finite-agreement-and-the-two-primes) covers these formulas.
Since \((j_L,m)=1\) for \(m\in\mathcal M\), raising to the power \(j_L\) permutes each primitive class.
Hence \(Y_j=Y_{j_0}\), proving the equivalence in (1) since \(j_0\le j\).
We also use that an exponential sum of rank at most \(n\) vanishes everywhere if it has \(n\) consecutive zeros.
On as many consecutive indices as there are distinct frequencies, factoring out the initial powers gives the invertible Vandermonde matrix.

Put \(\zeta_q=\exp(2\pi i/q)\) and
\[
                  H_j=\prod_{p\mid L}(1-\zeta_p^j).
\]
Its expansion has \(2^k\) distinct frequencies, since each subset of the primes gives a product of roots whose order is the product of those primes.
Indeed a power killing the product must kill each factor, as is seen by raising first to the product of the other prime orders.
The empty product has order one.
Thus \(H_j\ne0\) exactly on indices prime to \(L\).
Multiplication by any root of unity preserves the distinction between torsion and nontorsion frequencies.
The assumed nonzero value of the nontorsion part of \(G\) therefore gives a nonzero nontorsion part of \(H(Y-G)\).
This sum vanishes through \(K\) and has rank at most \(2^k(r+s)\), giving the bound before (2).
For \(G_j=2^j\) the choice \(W=H,\ B_j=2^jH_j\) realizes the equality case of (4).

One can also move the exceptional indices to multiples of arbitrarily high fixed powers.
Choose integers \(f_p\ge1\) for \(p\mid L\) and put \(J=\prod_{p\mid L}p^{f_p-1}\).
If \(p^{f_p}\nmid j\) for every \(p\mid L\), the unique divisor \(h\) of \(J\) satisfying \(h\mid j\) and \((j/h,L)=1\) is \(j_L\).
Thus the sum
\[
            \sum_{\substack{h\mid J,\ h\mid j\\(j/h,L)=1}}G_{j/h}
\]
agrees there with \(G_{j_0}\) and has rank at most \(sL\sum_{h\mid J}h\).
For each \(h\) choose an \(h\)-th root of each frequency of \(G\) and raise it to the power \(j\).
The indicator imposing \(h\mid j\) and \((j/h,L)=1\) has period \(hL\), so its expansion uses at most \(hL\) frequencies by the geometric series on each residue class.
This construction leaves the cost on \(r\) to be determined.

<a id="powers"></a>
## Vanishing on a progression for each prime

Write \(d=\operatorname{rk}W,\ t=\operatorname{rk}B\), with frequencies \(\beta_i\) for \(W\) and \(\gamma_l\) for \(B\).
Let \(P\) be the largest prime divisor of \(L\) for \(L>1\) and set \(P=1\) for \(L=1\).
Put
\[
 e_* = 1+DT(1+\lfloor\log_2 D\rfloor),\qquad
 K_1=L(D+T)D P^{e_*}.
 \tag{8}
\]
Assume \(K\ge K_1\).
Call a positive integer \(h\) exceptional if \(|\gamma_l/\beta_i|=2^{1/h}\) for some pair \(i,l\).
There are at most \(dt\) such integers since \(2^{1/h}\) is strictly decreasing.

Take \(h\) with all prime factors dividing \(L\) and \(hL(d+t)\le K\).
On \(j=h(a+Ln)\) with \(1\le a\le L,\ (a,L)=1\) and \(n\ge0\), we have \(j_0=a+Ln\).
For \(0\le n<d+t\) the two sides of (3) agree, and as sums in \(n\) their frequency lists are
\[
                 2^L\beta_i^{hL}\quad\text{and}\quad\gamma_l^{hL}.
\]
If \(h\) is not exceptional the lists are disjoint, since any equality implies the defining equality of absolute values.
By Vandermonde uniqueness their difference vanishes identically.
After collecting equal frequencies within each list, disjointness makes each sum vanish separately.
Since \(2^{a+Ln}\ne0\) and \(a\) ranges over the units, this gives
\[
            W_{hn}=0\qquad(n\ge1,\ (n,L)=1).
 \tag{9}
\]

Fix \(p\mid L\).
For each exceptional \(h\), a representation \(h=p^e i_L\) with \(1\le i\le d\) forces
\[
          v_p(h)-\lfloor\log_2 D\rfloor\le e\le v_p(h),
\]
where \(v_p\) counts the exponent of \(p\).
Thus the exceptional integers together exclude fewer than \(e_*\) positive choices of \(e\).
Choose \(1\le e_p\le e_*\) such that every \(p^{e_p}i_L\) for \(1\le i\le d\) is outside the exceptional set.
Each such integer is at most \(P^{e_*}D\), so (8) ensures the length required for (9).
Applying (9) with \(h=p^{e_p}i_L\) and \(n=i_0\) gives \(W_{p^{e_p}i}=0\) for \(1\le i\le d\).
The sequence \(i\mapsto W_{p^{e_p}i}\) has rank at most \(d\) even if some frequencies coalesce.
It vanishes everywhere.

<a id="classes"></a>
## Counting the frequency classes that survive multiplication

Write \(\mathcal U_q\) for the group of \(q\)-th roots of unity and put \(Q=\prod_{p\mid L}p^{e_p}\).
For each \(p\mid L\), two frequencies have equal \(p^{e_p}\)-th powers exactly when their quotient belongs to \(\mathcal U_{p^{e_p}}\).
The vanishing just obtained and exponential sum uniqueness show that the coefficients of \(W\) sum to zero on every coset of this subgroup.

In each coset of \(\mathcal U_Q\), fix a representative and use coordinates in \(\prod_{p\mid L}\mathcal U_{p^{e_p}}\) for the remaining factor.
The product map is injective by coprimality of the orders and both groups have \(Q\) elements, so these coordinates are unique.
Fill absent coefficients with zeros.
Every line obtained by varying one coordinate has sum zero.
A nonzero array with this property has at least \(2^k\) nonzero entries.
For \(k=0\) it has one entry.
For \(k\ge1\) a line through a nonzero entry meets at least two nonzero slices obtained by fixing its varying coordinate.
Each of those slices satisfies the line conditions in the other \(k-1\) coordinates, giving the bound by induction.
This proves (4).

Let \(\Gamma\) be the group of all roots of unity with orders prime to \(L\).
The intersection \(\Gamma\cap\mathcal U_Q\) consists only of the identity because every prime factor of \(Q\) divides \(L\).
Consequently the nonzero entries in one nonzero array lie in at least \(2^k\) distinct cosets of \(\Gamma\).
Every frequency of \(Y\) belongs to \(\Gamma\).
Multiplication by \(Y\) therefore keeps the contributions from distinct cosets disjoint.
We next bound the cancellations within a single coset for the example (5).

<a id="example"></a>
## Interpolation by all orders up to the observation length

For each \(d\ge1\), summing over the \(d\)-th roots of unity gives
\[
               \sum_{m\mid d}c_m(j)=d\,\mathbf1_{d\mid j}.
\]
Also \(\sum_{h\mid n}\mu(h)\) is one for \(n=1\) and zero otherwise by expanding \(\prod_{p\mid n}(1-1)\).
For \(1\le j\le K\) the divisors of \(j\) prime to \(L\) are exactly the divisors of \(j_0\), all at most \(K\).
Hence (5) gives
\[
       Y_j=\sum_{d\mid j_0}b_d
           =\sum_{e\mid j_0}2^e\sum_{h\mid j_0/e}\mu(h)
           =2^{j_0}.
 \tag{10}
\]
In particular the survival assumption in (1) holds since \(2\) is nontorsion.
Every \(b_d\) is positive because the term \(2^d\) exceeds \(\sum_{1\le e<d}2^e=2^d-2\).
Each \(m\le K\) prime to \(L\) occurs with coefficient at least \(b_m/m\), and every order in (5) has these properties.
The disjoint primitive classes give
\[
              r=\sum_{\substack{m\le K\\(m,L)=1}}\varphi(m)
                 \le\sum_{m=1}^K m\le K^2 .
 \tag{11}
\]

<a id="density"></a>
## An elementary count of large orders

For an integer \(A\ge2\) put \(F(A)=(1+\log A)^2\) with natural logarithm.
We first show
\[
           \prod_{p\le A}(1-1/p)\ge \frac{1}{6F(A)} .
 \tag{12}
\]
Let \(\mathcal S_A\) consist of all positive integers whose prime factors are at most \(A\).
Expanding the finite product of convergent geometric series gives
\[
 Z=\prod_{p\le A}(1-1/p)^{-1}
      =\sum_{n\in\mathcal S_A}\frac1n,\qquad
 \sum_{n\in\mathcal S_A}\frac{\log n}{n}
      =Z\sum_{p\le A}\frac{\log p}{p-1}.
\]
For the second identity expand \(\log n=\sum_{p\le A}v_p(n)\log p\).
For a fixed \(p\) the sum of \(1/n\) over \(n\in\mathcal S_A\) divisible by \(p^a\) is \(Z/p^a\) by division by \(p^a\).
Summing over \(a\ge1\) counts \(v_p(n)\) and gives \(Z/(p-1)\).
All terms are nonnegative.
The sum over primes is at most \((\log A)\sum_{i=1}^{A-1}1/i\le(\log A)(1+\log A)\le F(A)\), using the integral of \(1/x\).
Thus integers with \(\log n>2F(A)\) contribute at most \(Z/2\) to \(Z\).
The remaining contribution is at most \(1+2F(A)\) by the same integral comparison.
This yields \(Z\le2+4F(A)\le6F(A)\), proving (12).

Put \(R=L\prod_{p\le A}p\).
Counting residues on each prime power gives \(\varphi(R)/R=\prod_{p\mid R}(1-1/p)\), since exactly a fraction \(1/p\) are divisible by \(p\) and the coordinates combine independently by coprimality.
For any finite list \(0\le x_i\le1\), successive multiplication gives \(\prod_i(1-x_i)\ge1-\sum_i x_i\).
Applying this to the extra primes of \(L\) gives
\[
                \frac{\varphi(R)}R\ge\frac{9}{10}\frac1{6F(A)}
                                  =\frac3{20F(A)}.
\]
If \(K\ge4R\), the interval \(K/2<m\le K\) contains at least \(\lfloor K/(2R)\rfloor\ge K/(4R)\) disjoint blocks of \(R\) consecutive integers.
It therefore contains at least \(3K/(80F(A))\) integers prime to \(R\).

For every such \(m\), the same product inequality gives \(\varphi(m)/m\ge1-\sum_{p\mid m}1/p\), with all these primes greater than \(A\).
The total of these sums over the retained integers is at most
\[
        \sum_{A<p\le K}\frac{\lfloor K/p\rfloor}{p}
             \le K\sum_{n>A}\frac1{n^2}\le\frac K A
\]
by integration of \(x^{-2}\) from \(A\) to infinity.
Deleting at most \(2K/A\) integers leaves \(\varphi(m)\ge m/2\).

<a id="collisions"></a>
## Products that occur just once

Fix a nonempty coset of \(\Gamma\) in the spectrum of \(W\), with \(u\) frequencies.
Fix one of these frequencies \(\beta\).
For each other one \(\beta'\) in the coset let \(v>1\) be the order of \(\beta/\beta'\).
If \(\xi\) is primitive of order \(m\) and \(\beta\xi=\beta'\xi'\) for a frequency \(\xi'\) of (5), then \(n=\operatorname{ord}(\xi')\le K\).
Writing \(g=(m,v)\), we have
\[
              \xi^n=(\beta'/\beta)^n,\qquad
              m\mid ng,\qquad v\mid ng .
\]
Indeed the common value in the first equality has order dividing both \(m\) and \(v\).
Since \(m/g\) and \(v/g\) are coprime divisors of \(n\),
\[
                         K\ge n\ge mv/g^2 .
 \tag{13}
\]
For \(m>K/2\) prime to \(R\), a ratio of order \(v\le A\) has \(g=1\) and (13) is impossible.
For \(v>A\) it requires \(g>\sqrt{v/2}\).

Let \(\tau(v)\) count the positive divisors of \(v\).
There is an absolute constant \(C_0\) such that \(\tau(v)\le C_0v^{1/4}\).
Indeed for a prime power \(p^a\) with \(p\ge16\) we have \(a+1\le2^a\le p^{a/4}\).
For each of the finitely many smaller primes the ratios \((a+1)p^{-a/4}\) are bounded, since the ratio of successive terms tends to \(p^{-1/4}<1\).
Multiplying the bounds using \(\tau(v)=\prod_{p\mid v}(v_p(v)+1)\) proves the estimate.
For each fixed \(v>A\), the number of possible \(m\) is at most
\[
 \sum_{\substack{g\mid v\\g>\sqrt{v/2}}}\left\lfloor\frac K g\right\rfloor
          \le K\sqrt{2/v}\,\tau(v)
          \le C_1K A^{-1/4},\qquad C_1=\sqrt2\,C_0 .
 \tag{14}
\]
This bound is uniform even when the ratio changes with \(K\).

Choose an absolute integer \(A_0\ge2\) large enough that for every \(A\ge A_0\)
\[
                 \frac2A+C_1 A^{-1/8}\le\frac3{160F(A)} .
\]
Such a choice exists since \((1+x)^2e^{-x/8}\to0\) as \(x\to\infty\), for instance by \(e^{x/8}\ge(x/8)^3/6\) for \(x>0\).
Use \(A=A_0u^8\) and take
\[
            K_0(L,D,T)=\max\left(K_1,\ 4L\prod_{p\le A_0D^8}p\right).
 \tag{15}
\]
Then \(K\ge K_0\) ensures \(K\ge4R\) for every \(u\le D\).
For this fixed \(\beta\), discard all the possible collisions from (14) for the other \(u-1\) frequencies.
Since \(u A^{-1/4}\le A^{-1/8}\), the [count of large orders](#density) leaves at least
\[
   \frac{3K}{80F(A)}-\frac{2K}{A}-C_1uK A^{-1/4}
                       \ge\frac{3K}{160F(A)}
 \tag{16}
\]
orders with \(\varphi(m)\ge m/2>K/4\) and no collision.

Each primitive root of each order in (16) gives a distinct product with \(\beta\).
The exclusions cover every possible second representation with a different frequency of \(W\) in this coset, even one using an order outside (16).
Other cosets cannot contribute by the [separation of cosets](#classes).
Each product therefore has a nonzero coefficient in \(WY\) by the positivity of the weights in (5) and the nonzero coefficient at \(\beta\).
We may therefore sum these counts for all \(u\) choices of \(\beta\) even though their retained orders can differ.
The contribution from this coset is at least \(3uK^2/(640F(A_0u^8))\).
Since \(\log u\le\int_1^u x^{-1/2}\,dx\le2\sqrt u\),
\[
         1+\log(A_0u^8)\le(17+\log A_0)\sqrt u .
\]
Thus each coset contributes at least \(cK^2\) with \(c=3/(640(17+\log A_0)^2)\).
Using the count (16) with \(u=1\) and no frequencies to exclude also gives \(r\ge cK^2\) in (11), independently of the existence of a pair in (3).
At least \(2^k\) cosets contribute to \(WY\), so \(\operatorname{rk}(WY)\ge c\,2^kK^2\ge c\,2^k r\).
Subtracting \(B\) removes at most \(T\) frequencies, proving (6).

<a id="interpolation"></a>
## Eliminating the second sum by shifts

Return to (1) with general \(G\).
Let \(\Lambda\) be the spectrum of \(Y\) and \(\mathcal E\) the spectrum of \(G\).
For the shift \((EF)_j=F_{j+1}\) use the polynomial
\[
                        f(X)=\prod_{\beta\in\mathcal E}(X^L-\beta^L).
\]
It has degree \(Ls\), annihilates \(G\) when evaluated at \(E\), and involves only shifts by multiples of \(L\).
Thus if \(K>Ls\), (1) gives
\[
        0=(f(E)Y)_j
          =\sum_{\lambda\in\Lambda}
             a_{\operatorname{ord}(\lambda)}f(\lambda)\lambda^j
          \qquad(1\le j\le K-Ls,\ (j,L)=1).
\]
Suppose the full column rank assertion following (7) holds.
When \(K>Ls\) and \(K-Ls\ge C(2-\eta)^k r\), applying it with \(N=K-Ls\) forces \(f(\lambda)=0\) for every \(\lambda\in\Lambda\), since all the weights are nonzero.
Hence \(r\le Ls\), and the original binomial bound gives \(K<2^k(L+1)s\).
In the other cases either \(K\le Ls\) or \(K<C(2-\eta)^k r+Ls\).
As \(s\ge1\), all cases give (2) with \(C_L=2^k(L+1)\), including the empty spectrum of \(Y\).

<a id="boundary"></a>
## A kernel for the complete set of roots of unity of a given period

Suppose \(k\ge1\), enumerate the primes of \(L\) as \(p_0,\ldots,p_{k-1}\), and take \(M>L\) prime to \(L\).
Choose \(1\le a\le L\) satisfying \(a\equiv-iM\pmod{p_i}\) for \(0\le i<k\).
The congruences have a simultaneous solution since their moduli are pairwise coprime.
The only integers in \([1,kM]\) congruent to \(a\) modulo \(M\) are the \(a+iM\) for \(0\le i<k\), each divisible by \(p_i\).
The identity
\[
            \mathbf1_{j\equiv a\bmod M}
                  =\frac1M\sum_{\lambda^M=1}\lambda^{-a}\lambda^j
\]
therefore gives a nonzero kernel vector in (7).
These \(M\) columns comprise all the primitive classes of orders dividing \(M\), as required.
The coefficients in the kernel vector can vary within a primitive class.
The example concerns full column rank, which allows arbitrary coefficients on those columns.

<a id="limits"></a>
## What the two obstructions leave open

The bounds (4) and (6) constrain a proof that converts the observations into an identity \(WY=B\) on the full interval by (3) and counts the frequencies of the difference.
Even for \(s=1\), no fixed rank budgets \(D,T\) depending on \(L\) can give this conversion on every input with a uniform bound \(C(2-\eta)^k r+C_Ls\) on the rank of the difference.
Indeed one may choose \(k\) so large that \(c\,2^k>C(2-\eta)^k\) and take \(k\) distinct primes greater than \(10k\) to form \(L\).
For that fixed \(L\), (6) contradicts the proposed rank bound for all sufficiently large \(K\), since \(r\ge cK^2\).
The example itself has \(K/r\to0\), so it is compatible with (2).
It leaves open a method restricted to small \(r/K\), as well as (2) itself.
The kernel above requires a length exceeding \(k|\Lambda|\) in a uniform full column rank criterion and leaves the proposed exponential improvement in (7) undecided.

## Assessment history

### Decision multiplier-limits

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:24 |
| status | proved |
| reason | I adopt (3) through (7), the consequences proved from them and the stated interpolation implication after R3026. I checked the progression argument for multipliers varying with length, the exact source of the frequency count after multiplication and the order of magnitude of the example. The example lies at quadratic rank in the length. It leaves (2) open in the small rank regime. The final line ending was normalized for reproducible storage and verified in R3026. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1009 v2](#statement) | Bounded rank multipliers can require every binary factor in the count, even after completing the observations by stripping prime powers. |
| argument | [Stripped observations](#extension) | Removing valuations up to any fixed depth. |
| argument | [Progressions](#powers) | An exact cancellation requirement at each prime. |
| argument | [Rotation classes](#classes) | Minimum size of a nonzero coefficient array. |
| argument | [Interpolation](#example) | All orders through the observation length. |
| argument | [Orders](#density) | Lower counts with large totients. |
| argument | [Unique products](#collisions) | Frequency count after multiplication. |
| argument | [Sufficient condition](#interpolation) | Reduction to a restricted Vandermonde matrix. |
| argument | [Kernel](#boundary) | Failure at a linear factor in the prime count. |
| argument | [Scope](#limits) | Unresolved saving at low rank. |
| dependency | [C1004 v22](Yin_C_G1004_v22.md#patterns) | Earlier squarefree comparisons. |
| dependency | [C1004 v31](Yin_C_G1004_v31.md#translations) | Product of character differences. |
| dependency | [C1004 v22](Yin_C_G1004_v22.md#sums) | Primitive sums and uniqueness. |
| support | [R3009](../audits/reviews/Yin_R_G3009_v1.md#finite-agreement-and-the-two-primes) | Earlier formula check. |
| support | [R3026](../audits/reviews/Yin_R_G3026_v1.md#byte-level-confirmation) | Verification of the final line ending. |
| review | [R3026](../audits/reviews/Yin_R_G3026_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-multiplier-limits)
