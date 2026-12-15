---
author: Yin
---

# The denominator cost of binomial normalization after synthetic division

The [multiplier estimate in C872 v3](Yin_C_G0872_v3.md#operators) leaves open cancellation on an individual polynomial.
For the multiplier obtained by removing one root and testing on the quotient itself, almost the entire binomial denominator survives.
For any fixed relative error it suffices to control the norms of a bounded number of nonzero quotient coefficients, even when the degree of the coefficient field grows.

<a id="statement"></a>
## The multiplier and its value on the quotient

Use natural logarithms, the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) \(m=\log M\) and [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
For a finite array \(v\) in a number field \(K\) of degree \(D\), write
\[
 \mathfrak d_K(v)=\{t\in\mathcal O_K:t v_i\in\mathcal O_K\text{ for every }i\},
 \qquad
 \delta_K(v)=\frac{\log\mathrm N\mathfrak d_K(v)}{D}.
\]
Here \(\mathrm N\) is the absolute ideal norm.
When some coordinate equals one, \(\delta_K\) is exactly the finite term of [C872 v3, (1)](Yin_C_G0872_v3.md#statement).
For an arbitrary array the definition above includes the condition \(t\in\mathcal O_K\), equivalently adjoining a coordinate one for this finite term.

**Theorem.**
Let \(P=\sum_{j=0}^n a_j X^{n-j}\) run through any sequence of monic irreducible integer polynomials with \(a_n=\pm1\), \(n\to\infty\) and \(0<\mu=m(P)\le C\) for a fixed \(C\).
For any root \(\alpha\), set \(K=\mathbb Q(\alpha)\), \(d=n-1\), and
\[
 Q(X)=\frac{P(X)}{X-\alpha}=\sum_{i=0}^d q_i X^{d-i},
 \qquad B_i=\binom di,\qquad b_i=\frac{q_i}{B_i}.
\]
Multiplying the coefficient at index \(i\) by \(b_i\) sends \((X+1)^d\) to \(Q\) and \(Q\) itself to
\[
 R(X)=\sum_{i=0}^d c_i X^{d-i},
 \qquad c_i=b_iq_i=\frac{q_i^2}{B_i}.
\]
Then every \(q_i\) is nonzero and integral over \(\mathbb Z\), and
\[
 \boxed{\quad
 \frac{\log\mathrm N\mathfrak d_K(b)}{n}=d+o(d),
 \qquad
 \frac{\log\mathrm N\mathfrak d_K(c)}{n}=d+o(d).
 \quad}                                                               \tag{1}
\]
The denominator in the expression for \(c_i\) is \(B_i\), whereas the entrywise square \(b_i^2\) has denominator \(B_i^2\) before cancellation.
With the [binomial height](Yin_C_G0872_v3.md#statement) for the operator and the [ordinary coefficient convention for \(h_M\)](Yin_C_G0872_v3.md#relation-height) for the homogenization of its output,
\[
 \mathcal H(b)=\delta_K(b)+(1-1/n)\mu,\qquad
 0\le h_M(R)-\delta_K(c)\le 2(1-1/n)\mu.                              \tag{2}
\]
Thus both total heights are \(d+o(d)\).

The [support formula](#support) below gives the leading cost on arbitrary subsets of indices.
It also gives a [positive linear cost for \(P\) itself](#input) along any hypothetical sequence with \(\mu\to0^+\).
The [power extension](#powers) retains all multiplicities when roots coalesce.
For comparison, [integral divided differences](#archimedean) cost at least a positive multiple of their grade at infinity even when the ratio of the two units has height tending to zero.

<a id="support"></a>
## Arbitrary supports and subexponential norms

**Definition.**
For \(d\ge1\) let \(u_0,\ldots,u_d\in\mathcal O_K\) have nonempty support \(S=\{i:u_i\ne0\}\).
Write
\[
 H=\max_{i\in S}\frac{\log|N_{K/\mathbb Q}(u_i)|}{D},\qquad
 L_d(S)=\operatorname{lcm}_{i\in S} B_i,\qquad
 \tau_k(S)=\min_{\substack{i\in S\\1\le j\le k}}
          \max\left(\frac{i}{dj},\frac{d-i}{d(k+1-j)}\right)
             \quad(k\ge1).
\]
The two fractions have weighted mean \(1/(k+1)\) with weights \(j,k+1-j\).
Choosing \(j\) with \((j-1)/k\le i/d\le j/k\) gives the upper bound in
\[
                 \frac1{k+1}\le\tau_k(S)\le\frac1k .
\]

**Support formula.**
Let \(d\to\infty\), allowing the field, support and entries to vary.
Assume \(H=o(d)\), as holds in particular if \(\max_{\sigma,i}\log^+|\sigma u_i|=o(d)\), with \(\log^+0=0\).
For every fixed integer \(s\ge1\),
\[
 \frac1d\,\delta_K\!\left(\left(\frac{u_i}{B_i^s}\right)_{i=0}^d\right)
 =\frac{s}{d}\log L_d(S)+o(1)
 =s\sum_{k\ge1}\left(\frac1k-\tau_k(S)\right)+o(1).                   \tag{3}
\]
The sum is at most one.
The left side tends to \(s\) if and only if for every fixed \(m\ge2\),
\[
                \min_{\substack{i\in S\\1\le j<m}}
                     \left|\frac{i}{d}-\frac jm\right|\longrightarrow0. \tag{4}
\]
It suffices to check prime \(m\).
In particular, every support meeting each interval of fixed positive proportional width eventually has full cost.
So does the sparse support consisting of \(\lfloor d/\ell\rfloor\) for primes \(\ell\le T_d\), where \(T_d\to\infty\) arbitrarily slowly and \(T_d\le d\).
A bounded number of indices cannot give full cost.

<a id="prime-intervals"></a>
## One coefficient for each range of large primes

For the underlying binomial arithmetic compare [C345 v183](Yin_C_G0345_v183.md#prime) and the [source statements below](#sources).
Counting the multiples of each \(p^\nu\) in the three factorials gives
\[
 v_p(B_i)=\sum_{\nu\ge1}
   \left(\left\lfloor\frac d{p^\nu}\right\rfloor
        -\left\lfloor\frac i{p^\nu}\right\rfloor
        -\left\lfloor\frac{d-i}{p^\nu}\right\rfloor\right).           \tag{5}
\]
Each summand is zero or one and vanishes for \(p^\nu>d\).
Consequently \(L_d(S)\mid\operatorname{lcm}(1,\ldots,d)\).
For the full row the sharper [identity of Farhi, Theorem 1, p. 2](https://arxiv.org/pdf/0906.2295v2#page=2) gives
\[
 L_d(\{0,\ldots,d\})=\frac{\operatorname{lcm}(1,\ldots,d+1)}{d+1}.
\]
Only the divisibility from (5) is needed.

Let \(\sqrt d<p\le d\) be prime and set \(k=\lfloor d/p\rfloor\), \(r=d-kp\).
Writing \(i=ap+b\), \(0\le b<p\), the sole possible contribution in (5) is one exactly when \(b>r\).
This forces \(a<k\).
Equivalently, for some \(1\le j\le k\),
\[
                    d-(k+1-j)p<i<jp.                                \tag{6}
\]
Indeed the left endpoint is \((j-1)p+r\), so \(j=a+1\).
In particular \(r<i<p\) suffices.
Using all \(j\) gives the exact test
\[
             p\mid L_d(S)\quad\Longleftrightarrow\quad
                    d\tau_k(S)<p\le d/k                              \tag{7}
\]
within this range of \(k\).
Choose one minimizing pair \(i_k,j_k\) in the definition of \(\tau_k\).
Then \(p\mid B_{i_k}\) for **every** prime in (7) above \(\sqrt d\).
The strict lower endpoint handles equality at a multiple of \(p\).

<a id="norms"></a>
## Total loss from the numerators

Put \(v_i=u_i/B_i^s\), and use [integer prime ideal orders](../audits/literature/BGH21/Yin_U001.md#normalization).
For \(\mathfrak p\mid p\), let \(e_{\mathfrak p}=v_{\mathfrak p}(p)\) and \(\mathrm N\mathfrak p=p^{f_{\mathfrak p}}\).
The defining integrality conditions give
\[
 v_{\mathfrak p}(\mathfrak d_K(v))=
   \max_{i\in S}\big(s e_{\mathfrak p} v_p(B_i)-v_{\mathfrak p}(u_i)\big)_+,
 \qquad t_+=\max(t,0).
\]
Use the [degree and ideal norm formulas in C933 v4](Yin_C_G0933_v4.md#weights), in particular \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=D\).
Since \(L_d(S)^s\) clears the entire array, \((L_d(S)^s)\subseteq\mathfrak d_K(v)\) and \(\mathrm N\mathfrak d_K(v)\le L_d(S)^{sD}\).
For a prime in (7) above \(\sqrt d\) the loss from \(s e_{\mathfrak p}\) is at most \(v_{\mathfrak p}(u_{i_k})\).
Summing these losses times \(\log\mathrm N\mathfrak p\) over that whole range and all primes above it costs at most
\[
          \sum_{\mathfrak p}v_{\mathfrak p}(u_{i_k})\log\mathrm N\mathfrak p
          =\log|N_{K/\mathbb Q}(u_{i_k})|\le DH .
\]
This uses both integrality and nonvanishing.
There is no factor counting the rational primes in the range.

For \(1\le J\) integral with \(J+1\le\sqrt d\), the first \(J\) ranges leave only \(p\le x=d/(J+1)\).
By (5) each such prime contributes at most \(\log d\) to \(\log L_d(S)\).
We obtain
\[
 0\le s\log L_d(S)-\delta_K(v)
     \le JH+s\pi(x)\log d
     \le JH+O\!\left(\frac{s d}{J+1}\right).                         \tag{8}
\]
Here \(\pi(x)\ll x/\log x\) and \(x\ge\sqrt d\).
Taking \(d\to\infty\) for fixed \(J\), then \(J\to\infty\), proves the first equality in (3).
For example, choosing \(J+1\) of order \(\sqrt{d/(1+H)}\) within this range gives loss \(O_s(\sqrt{d(1+H)})\).

For the prime estimates use [Ked07, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus and residue both one, \(A=2\) and \(\epsilon=1\).
It gives \(\pi(x)=\operatorname{li}(x)+O(x/\log^2 x)\) and \(\psi(x)=\sum_{p^\nu\le x}\log p=x+o(x)\).
Splitting the logarithmic integral at \(\sqrt x\) gives the bound for \(\pi(x)\) used in (8).
The powers with \(\nu\ge2\) contribute at most \(\sqrt x\log x\), since each prime up to \(\sqrt x\) contributes at most \(\log x\).
Thus \(\vartheta(x)=\sum_{p\le x}\log p=x+o(x)\), and \(\log\operatorname{lcm}(1,\ldots,d)=\psi(d)\).
For each fixed \(k\), (7) gives the exact contribution for large \(d\) as
\[
 \vartheta(d/k)-\vartheta(d\tau_k(S))
                  =d(1/k-\tau_k(S))+o_k(d).
\]
The error is uniform in \(S\) since both arguments lie in \([d/(k+1),d/k]\).
No relative asymptotic in a shrinking interval is needed.
The remaining prime weight after \(J\) ranges is \(O(d/(J+1))\) as in (8), and the series tail in (3) is bounded by \(\sum_{k>J}1/(k(k+1))=1/(J+1)\).
This proves (3).

<a id="sparse"></a>
## Which tests retain the full cost

Each summand in (3) is bounded by \(1/(k(k+1))\).
Since these bounds sum to one, convergence to full cost is equivalent to \(\tau_k(S)\to1/(k+1)\) for every fixed \(k\), by nonnegativity of the deficits and the tail bound.
At \(m=k+1\), writing \(w=i/d\), the excess of the maximum defining \(\tau_k\) over \(1/m\) is
\[
             \max\left(\frac{w-j/m}{j},\frac{j/m-w}{m-j}\right).
\]
It lies between \(|w-j/m|/k\) and \(|w-j/m|\).
This proves (4).
For a prime divisor \(\ell\) of \(m\), every interior fraction with denominator \(\ell\) occurs also with denominator \(m\).
This proves the prime test and the example with \(\lfloor d/\ell\rfloor\).
The interval condition means that for each fixed \(0<\rho<1\), eventually every subinterval of \([0,d]\) of length \(\rho d\) contains a member of \(S\).
It supplies indices arbitrarily close after rescaling to \(1/m\) for each fixed \(m\).
Conversely, for any finite list of distinct primes the corresponding sets of interior fractions are pairwise disjoint, with positive separation between different sets.
Condition (4) eventually requires at least one separate index per prime in this list.

Since \(1-\tau_1(S)=\max_{i\in S}\min(i,d-i)/d\), the first summand alone gives
\[
             \frac{\delta_K(v)}d\ge
             s\max_{i\in S}\frac{\min(i,d-i)}d-o(1).                 \tag{9}
\]
In fact the cost is \(o(d)\) exactly when this maximum of relative distances tends to zero.
For sufficiency, both endpoints give minimum \(1/k\) in the definition of \(\tau_k\), so concentration at the two ends gives \(\tau_k\to1/k\) for each fixed \(k\) by continuity and finiteness of the choices of \(j\).
Use the same tail bound.
The size hypothesis matters even at full support, since \(u_i=B_i^s\) gives cost zero.

<a id="division"></a>
## Coefficients at every embedding

Comparing coefficients of \(P=(X-\alpha)Q\) gives \(q_0=1\) and \(q_i=a_i+\alpha q_{i-1}\) for \(1\le i\le d\).
Iterating and using \(P(\alpha)=0\) gives
\[
 q_i=\sum_{j=0}^i a_j\alpha^{i-j}
     =-\sum_{j=i+1}^n a_j\alpha^{i-j}.                              \tag{10}
\]
The second expression follows by subtracting \(\alpha^{i-n}P(\alpha)\) from the first.
The first is a monic polynomial in \(\alpha\) of degree \(i<n\).
This proves integrality and nonvanishing by minimality, including the endpoints.
As in the [two directions of synthetic division in L462 v215](../ledger/Yin_L_G0462_v215.md#division), use the first sum at \(|\sigma\alpha|\le1\) and the second at \(|\sigma\alpha|>1\).
Every power used then has modulus at most one, so
\[
                   \max_{\sigma,i}|\sigma q_i|
                       \le n\max_j |a_j| .
\]
The [coefficient estimate of C929 v2](Yin_C_G0929_v2.md#height) applies with its degree equal to \(n\), power cutoff one and \(\mu/n\to0\).
The unit is nontorsion by \(\mu>0\).
Thus the logarithm of this upper bound is \(o(d)\).
Apply (3) with \(s=1\) and full support, first to \(q_i\) and then to \(q_i^2\).
In both cases (4) holds by rounding \(d/m\) to an integer.
This proves (1) since \(D=n\).

Both \(b_0\) and \(c_0\) equal one.
Thus any nonzero scalar \(t\in K\) clearing either array \(v=b,c\) is integral and satisfies \((t)\subseteq\mathfrak d_K(v)\).
Its mean log modulus is \(n^{-1}\log|N_{K/\mathbb Q}(t)|\ge\delta_K(v)\).
The integer \(\operatorname{lcm}(1,\ldots,d)\) clears both arrays and has log \(d+o(d)\), so even the optimal scalar has this same leading cost.
This argument requires no principality of the denominator ideal.

For each embedding, [multiplicativity of Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) gives
\[
               m(\sigma Q)=\mu-\log^+|\sigma\alpha|.
\]
Summing the subtracted terms gives \(\mu\), since the embeddings give the full list of roots once.
The polynomial with binomial coefficients attached to \(\sigma b\) is exactly \(\sigma Q\).
For \(R\), use the [de Bruijn–Springer inequality in L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) with both complex polynomials equal to \(\sigma Q\).
At exponent \(j=d-i\) the multiplier is \(\sigma q_i/\binom dj=\sigma b_i\), giving precisely \(\sigma R\).
Hence \(0\le m(\sigma R)\le2m(\sigma Q)\), with the lower bound by monicity.
Averaging proves (2).

<a id="powers"></a>
## Several powers with their original multiplicities

More generally, under the hypotheses of (1) let the integer \(N\ge1\) vary with \(N\mu/n\to0\).
For every \(1\le r\le N\) use the [full powered polynomial of C929 v2](Yin_C_G0929_v2.md#powered-coefficients) and write
\[
 P_{[r]}=\prod_{P(\beta)=0}(X-\beta^r)=F^e,\qquad
 \frac{P_{[r]}}{X-\alpha^r}=\sum_{i=0}^d q_{r,i}X^{d-i}.
\]
Here \(F\) is the monic minimum of \(\alpha^r\) of degree \(t\), and \(e=n/t\) by the [embedding count in C929 v2](Yin_C_G0929_v2.md#height).
In particular the quotient always has degree \(d\).
Let \(H_N\) be the maximum modulus of the coefficients of all \(P_{[r]}\) for \(1\le r\le N\).
Using the two sums in (10) with the powered data and the same uniform coefficient estimate gives integral \(q_{r,i}\) with
\[
                \max_{r,i,\sigma}|\sigma q_{r,i}|\le n H_N,
                 \qquad \log(n H_N)=o(d).                            \tag{11}
\]

We show that no coefficient vanishes even if \(e>1\).
The descending coefficients \(w_0,\ldots,w_{t-1}\) of \(F/(X-\alpha^r)\) form a rational basis of \(\mathbb Q(\alpha^r)\) by the monic triangular expressions in (10) for \(F\).
Put \(f(Z)=Z^t F(1/Z)\) and \(g(Z)=f(Z)^{e-1}=\sum g_j Z^j\), using zero coefficients outside \(0\le j\le n-t\).
Both end coefficients of \(g\) are nonzero.
Multiplying \(F/(X-\alpha^r)\) by \(F^{e-1}\) and taking descending coefficients gives
\[
                         q_{r,i}=\sum_{a=0}^{t-1} w_a g_{i-a}.
\]
If \(q_{r,i}=0\), rational linear independence forces \(g_{i-t+1}=\cdots=g_i=0\).
The window would have to miss both endpoints, so \(t\le i<n-t\).
Let \(A=\sum_{j=0}^{i-t}g_jZ^j\).
Then \(A(0)=1\) and \(g-A\) is divisible by \(Z^{i+1}\).
Since \(fg'=(e-1)f'g\), the polynomial \(fA'-(e-1)f'A\) is divisible by \(Z^i\) and has degree at most \(i-1\).
It therefore vanishes.
It follows that \((A/g)'=0\), so \(A/g\) is constant in characteristic zero and equals one at zero.
This contradicts \(\deg A<\deg g\).

For any prescribed \(r_1,\ldots,r_J\) in this range and positive integer exponents \(a_1',\ldots,a_J'\), put \(u_i=\prod_{\ell=1}^J q_{r_\ell,i}^{a_\ell'}\).
The cost of \((u_i/B_i^s)_i\) is \(sd+o(d)\) for fixed \(s\ge1\) whenever
\[
                  \left(\sum_{\ell=1}^J a_\ell'\right)
                              \log(nH_N)=o(d).
\]
This includes any bounded total number of factors, uniformly in their selected powers.
Indeed (11) gives the norm hypothesis, and nonvanishing gives (4).
Restricting to any nonempty support gives (3) with the same bound, by setting the other entries equal to zero.
All these costs use \(K=\mathbb Q(\alpha)\) and division by \(n\), including when a powered minimum has smaller degree.
Taking all \(r_\ell=1\) includes entrywise powers of \(q_i\), with the exponent of \(B_i\) specified separately.

<a id="input"></a>
## Binomial normalization before division

Suppose now that irreducible integer polynomials satisfy \(m(P)\to0^+\).
Eventually they are nonconstant with both endpoints of modulus one, since a zero constant term would force an associate of \(X\) and \(M(P)\) bounds both endpoint moduli.
Normalize the leading sign.
The degrees \(n\) tend to infinity by [bounded-degree coefficient finiteness](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Let \(\epsilon_2,\eta_2>0\) be the constants for two intervals in [C345 v334, (1)](Yin_C_G0345_v334.md#statement), and set \(\epsilon=\min(\epsilon_2,1/4)\).
Once \(\mu<\eta_2\), the support cannot be contained in \([0,\epsilon n]\cup[(1-\epsilon)n,n]\).
Indeed these are two intervals of the allowed length, and reversal of indices preserves their union.
Using (9) with grade \(n\), \(K=\mathbb Q\), \(s=1\) and the same coefficient estimate at power one now gives
\[
 \liminf_{n\to\infty}
 \frac1n\,\delta_{\mathbb Q}\!\left(\left(\frac{a_i}{\binom ni}\right)_{i=0}^n\right)
                        \ge\epsilon>0.                               \tag{12}
\]
The quantity on the left uses the log of the least positive common denominator divided by the polynomial degree.
The same lower bound holds with \(a_i^2\) in the numerator, since squaring preserves the support and only doubles the log norm bound.
The [interval theorem and its application](Yin_C_G0345_v334.md#application) give an interior coefficient here, without asserting (4) for \(P\).

<a id="archimedean"></a>
## Integral divided differences at growing grade

For a separate comparison in the height of v3, consider a sequence of pairs of conjugate algebraic units \(x,y\) with \(t=x/y\) nontorsion.
Suppose \(h(t)\to0\) while the integer \(L\ge2\) tends to infinity at any rate.
Take \(K\) containing both units and \(D=[K:\mathbb Q]\).
Put
\[
 b_i'=\frac{x^i-y^i}{x-y}\quad(0\le i\le L),\qquad
 A_L=\frac1D\sum_{\sigma:K\hookrightarrow\mathbb C}
           m\!\left(\sum_{i=0}^L\binom Li\sigma(b_i')X^{L-i}\right).
\]
Here \(b_0'=0\), \(b_1'=1\), and the geometric sum gives integrality, so \(\mathcal H(b')=A_L\).
Let \(\lambda\) be Haar probability on \(\mathbb T=\{|z|=1\}\) and put
\[
 z_\sigma=\frac{\sigma t}{|\sigma t|},\qquad
 u_\sigma=\log|\sigma y|,\qquad
 V_z(w)=\log|z-w|-\log|1-w|,\qquad
 \kappa=\frac{7\zeta(3)}{2\pi^2}.
\]
Keeping the common radial contribution gives
\[
 \frac{A_L}{L-1}
  =\kappa+\frac1{2D}\sum_\sigma
       \int_{\mathbb T}\big(|u_\sigma|-|V_{z_\sigma}(w)|\big)_+
                       \,d\lambda(w)+o(1).                            \tag{13}
\]
Values at the finitely many singular points of each integral are immaterial.
In particular
\[
 \max\{\kappa,h(y)\}-o(1)
      \le\frac{A_L}{L-1}\le\kappa+h(y)+o(1).
\]
In fact \(A_L=(\kappa+o(1))L\) if and only if \(h(y)\to0\).
This includes any two roots of \(P\) in (1) with nontorsion ratio, since then \(h(x)=h(y)=\mu/n\) and \(h(t)\le2\mu/n\).

**Factorization.**
The binomial polynomial at grade \(L\) is
\[
 \frac{(X+x)^L-(X+y)^L}{x-y}
       =\prod_{\substack{w^L=1\\w\ne1}}
                  \big((1-w)X+x-wy\big).
\]
The factor at \(w=1\) has cancelled, leaving degree \(L-1\) with leading coefficient \(L\).
For \(a(w)=\log|1-w|\), \(b(v,w)=\log|v-w|\), write
\[
             F_u(a,b)=\max(a-u/2,b+u/2).
\]
Average with equal weights over all embeddings and independently over the \(L-1\) grid points \(w\ne1\), writing \(\mathbb E\) for this average.
The log measure of each linear factor after applying \(\sigma\) to \(x,y\) is
\[
 \max\{a(w),u_\sigma+b(\sigma t,w)\}
       =u_\sigma/2+F_{u_\sigma}\big(a(w),b(\sigma t,w)\big).
\]
Since \(\sum_\sigma u_\sigma=0\) for a unit, we have exactly
\[
 \frac{A_L}{L-1}
    =\mathbb E\,F_{u_\sigma}\big(a(w),b(\sigma t,w)\big).             \tag{14}
\]

<a id="tails"></a>
### Passage from the grid to the circle

The sequence of \(t\)'s is strict in \(\mathbb G_m\) because every proper algebraic subgroup is finite and \(t\) is nontorsion.
By [Bilu, Bil97, Theorem 1.1 and (1), printed p. 465](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures), the embedding measures of \(t\) converge weakly to \(\lambda\).
The theorem counts all embeddings of \(K\), also when \(t\) generates a proper subfield.
In particular the phases \(z_\sigma\) converge in distribution to \(\lambda\), since radial projection is continuous on \(\mathbb C^\times\).
Also \(D^{-1}\sum_\sigma|\log|\sigma t||=2h(t)\to0\) by the unit norm.

We claim that (14) equals
\[
        \frac1D\sum_\sigma\int_{\mathbb T}
          F_{u_\sigma}\big(a(w),b(z_\sigma,w)\big)\,d\lambda(w)+o(1).  \tag{15}
\]
To see this first clip each logarithm to \([-T,T]\) for fixed \(T>\log 2\), giving the value \(-T\) at a zero.
The clipped log of a distance is \(e^T\)-Lipschitz in either point.
The map \(F_u\) is 1-Lipschitz in the maximum norm, independently of \(u\).
Replacing \(\sigma t\) by \(z_\sigma\) therefore costs \(o(1)\) on average for fixed \(T\).
Indeed \(\left||\sigma t|-1\right|\) tends to zero in probability by the preceding log estimate, and the change is bounded by \(2T\).
The circle average then replaces the grid average with error \(O_T(1/L)\), uniformly in \(z_\sigma,u_\sigma\).
For this, subtract \(|u_\sigma|/2=F_{u_\sigma}(0,0)\), leaving a function bounded by \(T\) with uniform Lipschitz constant.
Compare each grid value with its adjacent arc of length \(2\pi/L\) and omit the single point at one.

It remains to justify the removal of both clips.
On the grid the upper error for \(a\) is zero, and for \(b\) it is at most \(\log^+|\sigma t|\) since \(|\sigma t-w|\le2\max(1,|\sigma t|)\).
Its mean tends to zero.
Both unclipped means are nonnegative, since
\[
 \prod_{w^L=1,\ w\ne1}|1-w|=L,\qquad
 \prod_{w^L=1,\ w\ne1}(t-w)=1+t+\cdots+t^{L-1}
                         \in\mathcal O_K\setminus\{0\}.
\]
In particular \(D(L-1)\mathbb E\,b(\sigma t,w)=\log|N_{K/\mathbb Q}(1+t+\cdots+t^{L-1})|\ge0\).
For each of \(a,b\), the mean loss from clipping below is the clipped mean minus the original mean plus the upper error.
Its upper limit is therefore at most
\[
                  \int_{\mathbb T}\max(-T,\log|1-w|)\,d\lambda(w).
\]
Indeed the clipped means converge to this integral by the same phase replacement and grid estimate for a single logarithm, using rotation invariance.
This integral tends to zero by [the circle formula for \(X-1\)](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
For each separate logarithm on the circle it is precisely the lower clipping error, uniformly in the phase, and the upper error vanishes.
The Lipschitz bound for \(F_u\) proves (15) without a bound on \(h(y)\) or a logarithmic test in Bilu's theorem.

<a id="reflection"></a>
### The constant and the common radial contribution

For fixed \(z\in\mathbb T\), reflection \(w\mapsto z\overline w\) interchanges the two chord lengths in (15) and preserves \(\lambda\).
Writing \(F_u(a,b)=(a+b+|b-a+u|)/2\) and using
\((|v+u|+|v-u|)/2=\max(|v|,|u|)\), we obtain
\[
 \int F_u(a(w),b(z,w))\,d\lambda(w)
   =\frac12\int \max(|V_z(w)|,|u|)\,d\lambda(w).
\]
Both separate logarithms have mean zero.
At \(u=0\) this integral is a bounded continuous function of \(z\), by the uniform clipping estimate on the circle.
Averaging it over \(z_\sigma\) therefore gives its Haar mean plus \(o(1)\).
For independent uniform \(z,w\), the phases \(w,z\overline w\) are independent uniform, giving the mean of the larger of two independent logarithmic chords.
It equals \(\kappa\) by the [Haar integral in C904 v113](Yin_C_G0904_v113.md#torus).
This is Smyth's evaluation in [Boy81, Appendix 1, (8), pp. 462–463](../literature/pdf/Boy81--published.pdf#page=10), where changing each uniform phase to its negative turns the two plus signs into minus signs.
Separating the excess over the value at zero proves (13).
The bounds follow from the maximum formula and \((2D)^{-1}\sum_\sigma|u_\sigma|=h(y)\).

To see necessity of \(h(y)\to0\) for the limit \(\kappa\), fix \(\eta>0\).
For every \(z\) choose a square root \(w_0\in\mathbb T\) of \(z\) with \(|1-w_0|\ge\sqrt2\).
At this point \(|z-w_0|=|1-w_0|\), and on \(|w-w_0|\le\min(1/4,\eta/2)\) both distances exceed one.
There \(|V_z(w)|\le2|w-w_0|\le\eta\) by the Lipschitz bound for the logarithm on \([1,\infty)\).
The arc has measure \(c_\eta>0\) independent of \(z\).
The correction in (13) is therefore at least \(c_\eta(2h(y)-\eta)_+/2\), by averaging the positive parts.
If the correction tends to zero, let \(\eta\downarrow0\) to obtain the necessity.
The upper bound already gives sufficiency.

The ratio hypothesis alone permits \(h(y)\to\infty\).
For instance take \(a=(2+\sqrt3)^{1/m}\) positive real, \(v=1+\sqrt2\) and \(x=v^m a\) as \(m\to\infty\).
Extend the automorphism of \(\mathbb Q(\sqrt2,\sqrt3)\) fixing \(\sqrt2\) and negating \(\sqrt3\) to an embedding of the field with \(a\) adjoined, by choosing a root of its transformed minimal polynomial.
Its image \(y\) of \(x\) is \(v^m\xi/a\) for some \(\xi^m=1\).
Both are units because \(v\) and \(a^m\) are units.
The identity \(t^m=(2+\sqrt3)^2\) gives nontorsion and \(h(t)=2h(2+\sqrt3)/m\), whereas \(h(y)=h(x)\ge m h(v)-h(a)\to\infty\).
These height identities follow from the [power and product formulas](Yin_C_G0933_v4.md#weights).

<a id="sources"></a>
## Proof provenance and scope

This proof draft is a project deduction by a research delegate for Sheng Yin, begun at 2026-12-15T19:57 UTC.
It develops the first proposal of a different strategy delegate, HeightTransfer, under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [2026-12-15 allocation](../strategies/Yin_S_G0001.md#adaptive-allocation).
The suggested test used synthetic division and the large primes detected by \(d\bmod p<i<p\).
The general array question, the two-interval application and the divided-difference comparison were also suggested in the assignment.
The argument here treats the actual output, optimizes the choice of a supporting index in each prime range, handles repeated powered roots and keeps the radial term in (13).

The search on 2026-12-15 UTC for binomial least common multiples, valuations and selected rows of Pascal's triangle supplemented the local divisibility argument.
[Far09, arXiv:0906.2295v2, Theorem 1 and the statement of Kummer's theorem, p. 2](https://arxiv.org/pdf/0906.2295v2#page=2) supplies the full-row identity for comparison and attributes the carry description of the valuation.
We use the exponent convention made explicit there before Proposition 2.
[Hub26, Felix Huber, arXiv:2609.23024v2, (2.1)–(2.2), p. 4](https://arxiv.org/pdf/2609.23024v2#page=4) records Legendre's formula and (5).
His [Lemma 5.2 and Corollary 5.3, pp. 8–9](https://arxiv.org/pdf/2609.23024v2#page=8) treat primes forced by the number of distinct row entries selected, and [Lemma 5.4, pp. 11–12](https://arxiv.org/pdf/2609.23024v2#page=11) describes nested sets for the first two ranges under its row restrictions.
These are attribution and comparison at the indicated passages.
Equations (5)–(8) derive the test and the norm loss for the actual support directly.
No extremal theorem for distinct entries or priority claim is needed.

The direct project inputs are the [v3 conventions and multiplier calculation](Yin_C_G0872_v3.md#decision-number-field-binomial-arrays), the [norm weights](Yin_C_G0933_v4.md#weights), the [full coefficient and multiplicity estimates](Yin_C_G0929_v2.md#decision-complete-resultant-triples), the [two-interval implication](Yin_C_G0345_v334.md#decision-effective-interval-mahler-gap-reviewed) and the [independent-chord integral](Yin_C_G0904_v113.md#decision-bounded-measure-time-screen-reviewed), each only at the steps linked above.
For (2) we use [Pri08, (1.1) and Theorem 1.1, pp. 255–256](../audits/literature/Pri08/readme.md) at the previously inspected complex composition scope.
The [modulus-one prime estimate](../literature/pdf/Ked07.pdf#page=3) and [one-dimensional equidistribution](../literature/pdf/Bil97--published.pdf#page=1) were checked at statement and convention level in the cited editions.
For Smyth's constant the maximum integral and evaluation in Appendix 1 were checked against the project formula.
No full external proof audit is asserted.

The argument starts from the complete integer polynomial, its root and all embeddings.
Indeed \(P=(X-\alpha)Q\), and the few indices in (8) are chosen after the support and arithmetic bounds have been established.
No inference of integrality from a [deficient rational linear observation](Yin_C_G0910_v16.md#observations) is involved.
Equation (1) excludes a sublinear normalized denominator cost even on this particular input to its own multiplier.
The estimate concerns the entire output and leaves the cost of retaining only a chosen factor or using a different transformation open.
It gives neither a uniform positive Mahler gap nor a sequence of positive total measures tending to zero.

## Assessment history

### Decision denominators-after-division

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:16 |
| status | proved |
| reason | Selected nonzero coefficients suffice for the large-prime cost, and synthetic division provides them with small norms. Both the proposed multiplier and its value on the quotient pay the full linear cost asymptotically. The separate divided difference limit has the indicated correction for the height of its second argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C872 v4 statement](#statement) | The cost of both arrays in (1), the [support theorem](#support), [powers](#powers), [original inputs](#input) and [divided difference estimates](#archimedean) with all their limit hypotheses. |
| argument | [Support formula](#support) | Varying number fields, nonempty supports, norm hypothesis, fixed powers, (3)–(4) and examples. |
| argument | [Prime intervals](#prime-intervals) | Floor counts, carries, strict endpoints, (5)–(7) and one common minimizing pair per range. |
| argument | [Norm losses](#norms) | Ideal containment, all prime ideals, (8), optimized cutoff, uniform absolute prime errors and both limits. |
| argument | [Sparse tests](#sparse) | Prime denominators, rounding, separated fractions, (9), sublinear cost and the size counterexample. |
| argument | [Synthetic division](#division) | Both expressions in (10), nonvanishing, all embeddings, scalar optimum, kernel and output estimates. |
| argument | [Powered quotients](#powers) | Multiplicity, (11), basis, zero window, differential identity, products, restrictions and normalization. |
| argument | [Original input](#input) | Endpoint signs, degree escape, interval contrapositive, reversal and (12) for both numerators. |
| argument | [Divided differences](#archimedean) | Unit hypotheses, integrality, grade, factorization, grid average, (13)–(14) and the root-pair specialization. |
| argument | [Logarithmic tails](#tails) | Strictness, all embeddings, clipping, centering, grid norms and (15) with independent rates. |
| argument | [Reflection and sharpness](#reflection) | Symmetry, continuous phase test, Haar constant, radial correction, both implications and divergent example. |
| argument | [Provenance and scope](#sources) | Attribution, actual inputs, full arithmetic observation, excluded cancellation and limits of the result. |
| dependency | [Linear observations](Yin_C_G0910_v16.md#observations) | The deficient-rank comparison only, with no inference of integrality from selected coordinates. |
| dependency | [Binomial height](Yin_C_G0872_v3.md#statement) | Grade, all embeddings, integer orders and finite maximum before binomial multiplication in (1). |
| dependency | [Ordinary height](Yin_C_G0872_v3.md#relation-height) | Finite maximum on the actual coefficients of a binary form. |
| dependency | [Multipliers](Yin_C_G0872_v3.md#operators) | Kernel, optimal test and denominator ideal with first coordinate one. |
| dependency | [Binomial selection](Yin_C_G0872_v3.md#decision-number-field-binomial-arrays) | Selected conventions and multiplier argument with their review. |
| dependency | [Weights](Yin_C_G0933_v4.md#weights) | Degree sum, ideal norms, extensions, product formula and elementary projective height identities only. |
| dependency | [Powered data](Yin_C_G0929_v2.md#powered-coefficients) | Full conjugate list and maximum coefficient before any degree reduction. |
| dependency | [Powered heights](Yin_C_G0929_v2.md#height) | Exact multiplicity, uniform minimum degree, circle estimate and limit with collisions. |
| dependency | [Powered selection](Yin_C_G0929_v2.md#decision-complete-resultant-triples) | Unconditional coefficient and embedding inputs only. |
| dependency | [Haar integral](Yin_C_G0904_v113.md#torus) | Independent chords, angular weight, Abel limit and odd reciprocal cubes. |
| dependency | [Integral selection](Yin_C_G0904_v113.md#decision-bounded-measure-time-screen-reviewed) | Selected Haar calculation only. |
| dependency | [Interval theorem](Yin_C_G0345_v334.md#statement) | Positive constants for two intervals, irreducibility, positive measure and nonzero constant term. |
| dependency | [Interval application](Yin_C_G0345_v334.md#application) | Endpoint representatives, disjoint occupied bands, Laurent gcd and bounded degrees. |
| dependency | [Interval selection](Yin_C_G0345_v334.md#decision-effective-interval-mahler-gap-reviewed) | Selected proof and evidence for the two-interval implication. |
| dependency | [Bil97 orbit measures](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Strict sequences, absolute height, all embeddings and bounded continuous tests in dimension one. |
| dependency | [Bilu original](../literature/pdf/Bil97--published.pdf#page=1) | Printed p. 465, (1), embedding measure and Theorem 1.1 at statement depth. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen integral, integrable circle zeros, root product, multiplicativity, height and bounded-degree finiteness. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Integer prime ideal valuations and absolute residue norms only. |
| dependency | [Ked07 estimates](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Absolute errors for the prime count and prime-power sum at modulus one. |
| dependency | [Kedlaya original](../literature/pdf/Ked07.pdf#page=3) | Page 3, definitions and Theorem 4 with fixed parameters at statement depth. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md) | [Printed pp. 255–256](https://math.okstate.edu/people/igor/multineq.pdf#page=1), complex polynomials, (1.1), Theorem 1.1 and (1.2). |
| dependency | [Composition formula](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned coefficient multiplier with the binomial kernel. |
| dependency | [Smyth evaluation](../literature/pdf/Boy81--published.pdf#page=10) | Appendix 1, (8), pp. 462–463, maximum of two independent log chords and the series constant. |
| support | [Individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Applicable research scope only. |
| support | [Joint contract](../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities and both alternatives for all nonzero integer polynomials. |
| support | [Current allocation](../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC individual output test and full arithmetic observation, as context only. |
| support | [Division precedent](../ledger/Yin_L_G0462_v215.md#division) | The two directions of division and their coefficient bound. |
| support | [Binomial precedent](Yin_C_G0345_v183.md#prime) | Divisibility by the lcm from the factorial valuation count only. |
| support | [Far09](../literature/pdf/Far09--arxiv-v2.pdf#page=2) | Theorem 1, Kummer statement and exponent convention before Proposition 2, for comparison and attribution. |
| support | [Hub26](../literature/references.bib) | [Version 2, p. 4](https://arxiv.org/pdf/2609.23024v2#page=4), (2.1)–(2.2), [pp. 8–9](https://arxiv.org/pdf/2609.23024v2#page=8), Lemma 5.2 and Corollary 5.3, and [pp. 11–12](https://arxiv.org/pdf/2609.23024v2#page=11), Lemma 5.4, for attribution and comparison only. |
| review | [R1965](../audits/reviews/Yin_R_G1965_v1.md#finding) | Independent whole-proof review of the interval and support choices, norm losses, powers with collisions, shrinking inputs and both directions of the sharpness assertion. |

## Current assessment

[Selected decision](#decision-denominators-after-division)
