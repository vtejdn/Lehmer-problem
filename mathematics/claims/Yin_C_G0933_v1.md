---
author: Yin
---

# Large residue orders and the radical of a power minus one

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\) with total logarithmic Mahler measure \(\mu\le1\).
How far below \(n\mu\) can the sum of the log norms of the distinct prime ideals dividing \(1-\alpha^n\) fall?
On each interval \([N,2N]\) with \(N\ge d^{1+\kappa}\), repeated divisibility at the first return to one modulo prime ideals of large residue order accounts for this deficit up to \(\eta n\mu\), except at \(O_{\kappa,\eta}(d)\) exponents.
Here \(\kappa,\eta>0\) are arbitrary fixed constants.

A research delegate for Yin developed this project proof draft on 2026-12-15T06:35 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) under the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The same delegate first proposed the decomposition and the count of exceptional exponents as agent-S.
The main researcher suggested testing the [numerical hypothesis below](#hypothesis) on the original field after reading [Sut26, section SharpHigherABC, 12 December 2026](https://math.mit.edu/~drew/abc/) and [ZY26, §6.4](https://hexagonmath.org/pdf/2612.01709v1#page=11).
The project deduction combines the [individual cyclotomic valuations](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) with a count of the indices at which large contributions can first occur.
We use \(\alpha\) in its original field, with all conjugates and the valuations in the maximal order.
The marked element \(\alpha\) determines its monic irreducible polynomial, so the input retains all coefficients in the [observation problem](Yin_C_G0910_v16.md#statement).

<a id="statement"></a>
## Concentration of the deficit on a multiplicative interval

Let \(\alpha\) be a nontorsion algebraic unit with monic minimal polynomial \(P\), field \(K=\mathbb Q(\alpha)\), degree \(d\ge2\) and conjugates \(\alpha_1,\ldots,\alpha_d\).
Use natural logarithms and the [Smy08-U001 normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
  0<\mu=m(P)=\sum_{i=1}^d\log^+|\alpha_i|=d h(\alpha)\le1.
\]
No reciprocity or preservation of degree under powers is required.
For a prime ideal \(\mathfrak p\) of \(\mathcal O_K\) above \(p\), write \(v_{\mathfrak p}\) for its integer valuation, \(e_{\mathfrak p}=v_{\mathfrak p}(p)\), \(f_{\mathfrak p}\) for its residue degree and \(\mathrm N\mathfrak p=p^{f_{\mathfrak p}}\).
Write \(o_{\mathfrak p}\) for the multiplicative order of the image of \(\alpha\) in the residue field.
It divides \(\mathrm N\mathfrak p-1\).
For each positive integer \(n\) set
\[
  C_n=|N_{K/\mathbb Q}(\alpha^n-1)|,\qquad
  R_n=\sum_{o_{\mathfrak p}\mid n}\log\mathrm N\mathfrak p,\qquad
  H_n=n\mu/d .
\]
Thus \(R_n\) is the logarithm of the norm of the ideal radical, before division by \(d\).
All three quantities use the original field.

<a id="initial-excess"></a>
**Definition.**
Fix \(\kappa>0\), take a real \(N\ge d^{1+\kappa}\) and put
\[
  \gamma=\frac{\kappa}{2(1+\kappa)},\qquad Q=N^{1-\gamma}.
\]
For \(n\in[N,2N]\cap\mathbb Z\) define the weighted excess at the first return by
\[
 W_n(N)=
 \sum_{\substack{o_{\mathfrak p}\mid n,\ o_{\mathfrak p}>Q\\
                  p\nmid 2n,\ e_{\mathfrak p}=1,\ P'(\alpha)\notin\mathfrak p}}
 \bigl(v_{\mathfrak p}(\alpha^{o_{\mathfrak p}}-1)-1\bigr)
                  \log\mathrm N\mathfrak p .                                      \tag{1}
\]
The derivative condition says that the chosen residue root of \(P\) is simple.
It allows other roots to be multiple at the same rational prime.
For the cyclotomic polynomial \(\Phi_q\) of order \(q=o_{\mathfrak p}\), the valuation in (1) is \(v_{\mathfrak p}(\Phi_q(\alpha))\), since no smaller divisor of \(q\) gives a return.

**Unconditional estimate.**
For every \(\kappa,\eta>0\) there is a constant \(B_{\kappa,\eta}\) independent of \(\alpha,d,N\) such that
\[
 \boxed{\quad
 \#\{n\in[N,2N]\cap\mathbb Z:
       |n\mu-R_n-W_n(N)|>\eta n\mu\}
         \le B_{\kappa,\eta}d .
 \quad}                                                                          \tag{2}
\]
The count applies separately on each interval and includes composite exponents.
It gives no guarantee that an exponent chosen from the polynomial avoids the exceptional set.

<a id="hypothesis"></a>
## A numerical hypothesis for triples

For a number field \(F\) of degree \(D\) set \(\delta_F=D^{-1}\log|\operatorname{disc}F|\).
Use integer valuations and absolute ideal norms in \(F\) as above.
For \(x=[a_1:a_2:a_3]\) with nonzero coordinates in \(F\), the conventions are
\[
 \begin{aligned}
 h(x)&=\frac1D\left(
  \sum_{\sigma:F\hookrightarrow\mathbb C}\log\max_i|\sigma(a_i)|
     -\sum_{\mathfrak P}\min_i v_{\mathfrak P}(a_i)\log\mathrm N\mathfrak P
                       \right),\\
 \operatorname{rad}_F(x)&=\frac1D
    \sum_{\mathfrak P:\,\min_i v_{\mathfrak P}(a_i)<\max_i v_{\mathfrak P}(a_i)}
                                  \log\mathrm N\mathfrak P .
 \end{aligned}
\]
The archimedean sum counts both complex embeddings in each conjugate pair.
The finite sums run over nonzero prime ideals.
Common rescaling leaves the height unchanged by the product formula and preserves the valuation differences.

**SharpHigherABC hypothesis for this test.**
For every \(\varepsilon,u>0\) there is \(C_{\varepsilon,u}>0\) depending only on those two parameters such that for every number field \(F\) and every \(a_1,a_2,a_3\in F^\times\) with \(a_1+a_2+a_3=0\),
\[
 \boxed{\quad
 h(x)\le(1+\varepsilon)\operatorname{rad}_F(x)
       +C_{\varepsilon,u}D^u(1+\delta_F).
 \quad}                                                                          \tag{H}
\]
There is no exceptional hypersurface for these triples.

This is the supplied numerical specialization of the asserted Theorem B of family 383 with equal base and extension fields, relative degree bound \(b=1\) and length parameter \(2\) for three coordinates.
The delegate independently read [ZY26, version 2612.01709v1, proof of Proposition 6.2, p. 11](../literature/pdf/ZY26.pdf#page=11) and the identification of reference [5] on p. 12.
That proof takes equal fields, \(b=1\) and \(\varepsilon=1\), drops the relative ramification term and displays the coefficient \(2\) subject to a polynomial nonvanishing condition.
In (H) the arbitrary positive \(\varepsilon,u\), the stated uniformity and the absence of an exceptional set at length three are hypotheses supplied for the project test.
The argument leaves (H) unproved and uses neither Ope26l nor Ope26m as a premise.

<a id="application"></a>
## Consequences for single powers

Put \(x_n=[\alpha^n:1-\alpha^n:-1]\).
For every finite extension \(L/K\) one has unconditionally
\[
 0\le \operatorname{rad}_K(x_n)-\operatorname{rad}_L(x_n)\le\delta_L.              \tag{3}
\]
Under (H), for every fixed \(\rho>0\) one has
\[
 \frac{R_n}{n\mu}=1+o(1)\qquad
 (d\longrightarrow\infty,\ H_n\ge d^\rho),                                      \tag{4}
\]
uniformly over the units above and over all such exponents.
In particular, under (H), \(W_n(N)=o(n\mu)\) uniformly over **all** exponents in the intervals of (2) as \(d\to\infty\) with \(\kappa\) fixed.
The [last section](#gap-test) specifies what would have to be forced on a hypothetical shrinking sequence for this application to prove a gap.

<a id="argument"></a>
## Proof of the unconditional estimate

We first group contributions by integers \(q\) so that a contribution assigned to \(q\) occurs at every multiple of \(q\) in the interval.
An estimate at \(n=q\) itself will bound how much that contribution can affect the whole interval.

<a id="archimedean"></a>
### Conjugates close to roots of unity

Put \(w_i=\alpha_i\) if \(|\alpha_i|\le1\) and \(w_i=\alpha_i^{-1}\) otherwise.
Then
\[
  \log C_n=n\mu+\sum_i\log|1-w_i^n|,\qquad
  \log C_n\le n\mu+d\log2 .                                                       \tag{5}
\]
Compare the use of distances to primitive roots in [Ste13, author manuscript, §4, pp. 5–6](../audits/literature/Ste13/readme.md#ste13-discovery-screen).
Here we count contributions to the cyclic norm at all multiples of an order directly.

For each \(i\), assign \(w_i\) to \(\zeta\) if \(\zeta\) has order at most \(2N\) and
\[
 |w_i-\zeta|<r,\qquad r=(100N^3)^{-1}.
\]
Distinct such roots have arguments in turns separated modulo one by at least \(1/(4N^2)\), by subtracting the reduced fractions.
Their Euclidean distance is at least \(1/N^2\), since \(2\sin(\pi t)\ge4t\) for \(0\le t\le1/2\).
Thus each \(i\) gets at most one assignment.
There is no equality \(w_i=\zeta\) since \(\alpha\) is nontorsion.
Let \(A_q\) be the sum of \(-\log|w_i-\zeta|\) over all assignments of exact order \(q\).
These numbers are nonnegative and at most \(d\) of them are nonzero.

For each integer \(1\le n\le2N\), if the assigned order divides \(n\), then with \(z=w_i/\zeta\) one has
\[
  |1-w_i^n|=|1-z|\left|\sum_{k=0}^{n-1}z^k\right|.
\]
As \(|z|\le1\), we have \(|z^k-1|\le k|z-1|\), so the sum differs from \(n\) by at most \(n(n-1)r/2<n/2\).
In every other case \(|1-w_i^n|\ge r/4\).
Indeed, if it were smaller, the principal logarithm \(s=\log(w_i^n)\) would satisfy \(|s|\le2|1-w_i^n|\) by integration along the segment from \(1\).
Then \(w_i\exp(-s/n)\) would be an \(n\)-th root of unity at distance at most \(2|s|/n<r\) from \(w_i\), forcing such an assignment.
Together with the upper bound \(2\) for the distance after powering, this proves
\[
 n\mu-\log C_n=\sum_{q\mid n} A_q+O(d\log(2N))\qquad(1\le n\le2N).                 \tag{6}
\]

<a id="finite"></a>
### Initial valuations and cancellation in a lift

Use [C256 v1, (1) and (3)](Yin_C_G0256_v1.md#content-versus-ideal-norm) for the full ideal norm and [its prime-to-\(p\) equality (8)](Yin_C_G0256_v1.md#fixed-prime-actual-growth).
For a fixed \(\mathfrak p\mid p\), abbreviate \(o=o_{\mathfrak p}\), \(e=e_{\mathfrak p}\) and put
\[
 b_j=v_{\mathfrak p}(\alpha^{op^j}-1)\quad(j\ge0).
\]
These are positive integers.
If \(o\nmid n\) the valuation of \(\alpha^n-1\) is zero.
Otherwise it is \(b_{v_p(n)}\), since \(p\nmid o\) and raising a unit congruent to one to a power prime to \(p\) preserves the valuation of its difference from one.

By the [individual layer formula of C265 v1](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers), the only nonzero \(v_{\mathfrak p}(\Phi_q(\alpha))\) occur at
\[
 q=o\ \text{with value } b_0,\qquad
 q=op^{j+1}\ \text{with value } b_{j+1}-b_j\quad(j\ge0).
\]
Indeed these values sum over \(q\mid n\) to exactly the valuation just computed, and cyclotomic factorization determines the values recursively.
Use the [critical equality of C265 v1, (4)–(5)](Yin_C_G0265_v1.md#old-layer-exception-threshold) in integer valuations to write
\[
 b_{j+1}-b_j=\min\{(p-1)b_j,e\}+c_{\mathfrak p,j},\qquad
 c_{\mathfrak p,j}\ge0.                                                         \tag{7}
\]
In the binomial expansion at \(1\), the linear and last terms have valuations \(e+b_j\) and \(pb_j\), and every intermediate term has valuation strictly greater than \(e+b_j\).
Hence \(c_{\mathfrak p,j}=0\) unless \((p-1)b_j=e\).
The \(b_j\) strictly increase, so equality can hold at most once.
At equality all earlier steps were below the threshold and \(b_j=p^j b_0\).
Consequently
\[
  p^j(p-1)\le e,\qquad p^{j+1}\le2e,\qquad op^{j+1}\le2do.                       \tag{8}
\]
For \(e=1\) equality of the two term valuations requires \(p=2\), \(j=0\) and \(b_0=1\).
Each unramified prime ideal above \(2\) therefore contributes at most one possible index \(2o_{\mathfrak p}\).
There are at most \(d\) such ideals by \(\sum_{\mathfrak p\mid2}e_{\mathfrak p}f_{\mathfrak p}=d\).
This bounds the number of indices even when the cancellation at an individual index is large.

For \(q\ge1\) define
\[
 J_q=
 \sum_{o_{\mathfrak p}=q}(b_0-1)\log\mathrm N\mathfrak p
 +\sum_{\mathfrak p,j:\ o_{\mathfrak p}p^{j+1}=q}
                        c_{\mathfrak p,j}\log\mathrm N\mathfrak p ,              \tag{9}
\]
where \(b_0\) in each term is taken at that ideal.
Both sums have finite support for fixed \(q\), since the contributing ideals divide \(\alpha^q-1\).
The radical already counts one copy of each ideal at its first return.
Summing the remaining initial valuations and (7) gives
\[
  0\le \log C_n-R_n-\sum_{q\mid n}J_q
       \le \sum_{p\mid n}v_p(n)\log p
               \sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}
       =d\log n.                                                                \tag{10}
\]
In particular a prime ideal retains its initial excess at all multiples of its order, while a cancellation in (7) is retained only at multiples of the corresponding \(op^{j+1}\).

<a id="decomposition"></a>
### A bound at the first contributing index

Combining (6) and (10) gives, with absolute implied constants,
\[
 n\mu-R_n=\sum_{q\mid n}(A_q+J_q)+O(d\log(2N))\qquad(1\le n\le2N).               \tag{11}
\]
Every summand is nonnegative.
Keeping the same assignments and using (11) at \(n=q\) gives
\[
 0\le A_q+J_q\le q\mu+O(d\log(2N))\qquad(1\le q\le2N),                           \tag{12}
\]
because \(R_q\ge0\).
The use of exponents below \(N\) in (11) is essential here.

For the rest of the count take \(N\le n\le2N\).
All asymptotic estimates as \(N\to\infty\) are uniform for \(2\le d\le N^{1-2\gamma}\), which is precisely the degree restriction from \(N\ge d^{1+\kappa}\).
For the nonzero nontorsion number \(\alpha\) of degree \(d\ge2\), [Vou96, Corollary 2, author version p. 4](../audits/literature/Vou96/Yin_U001.md#height) gives the first inequality below.
The second follows from \(d/Q\le N^{-\gamma}\) and \(d\le N\).
\[
 \mu>2/(\log(3d))^3,\qquad
 \frac{d\log(2N)}{Q\mu}\ll N^{-\gamma}\log^4(3N)=o(1).                            \tag{13}
\]
This is the sole external height lower bound used in the count.
It is used at the statement scope recorded in Vou96-U001.
The delegate checked the [printed inequality](../literature/pdf/Vou96--arxiv-v1.pdf#page=4) without inspecting the source proof.

Write \(\tau(n)\) for the number of positive divisors.
For every \(a>0\), \(\tau(n)\ll_a n^a\), since \(k+1\le2^k\le p^{ak}\) for \(p\ge2^{1/a}\), and \(\sup_{k\ge0}(k+1)p^{-ak}<\infty\) at each remaining prime.
Taking \(a=\gamma/2\) in this bound and using (12)–(13) yields
\[
 \sum_{\substack{q\mid n\\q\le Q}}(A_q+J_q)
 \ll \tau(n)(Q\mu+d\log(2N))=o(n\mu).                                           \tag{14}
\]
The error in (11) is likewise \(o(n\mu)\).

<a id="discriminants"></a>
### The cost of ramification and multiple residue roots

For any number field \(F\), with absolute ramification indices \(e_{\mathfrak P}\), one has
\[
 \sum_{\mathfrak P}(e_{\mathfrak P}-1)\log\mathrm N\mathfrak P
       \le\log|\operatorname{disc}F|.                                           \tag{15}
\]
This is the lower bound from [Con26g-U001, Theorem 4.8, p. 11 and (4.12), p. 18](../audits/literature/Con26g/Yin_U001.md#con26g-u001).
We give the trace argument to make the multiplicities explicit.
In \(\mathcal O_F/p\mathcal O_F\) the ideal of nilpotents has dimension
\([F:\mathbb Q]-\sum_{\mathfrak P\mid p}f_{\mathfrak P}\) over \(\mathbb F_p\), since the reduced quotient is the product of the residue fields.
Its elements pair to zero with every element under the reduced trace form, as multiplication by a nilpotent has trace zero.
The nullity of the integral trace matrix modulo \(p\) is therefore at least \(\sum_{\mathfrak P\mid p}(e_{\mathfrak P}-1)f_{\mathfrak P}\).
By lifting invertible row operations modulo \(p\) to integral operations with determinant prime to \(p\), we get at least that many rows divisible by \(p\).
The \(p\)-adic valuation of the determinant is therefore at least that nullity.
This gives (15) after summing over \(p\).

In the original field,
\[
 |\operatorname{disc}K|\le|\operatorname{disc}P|
   =|N_{K/\mathbb Q}P'(\alpha)|\le d^d\exp(2(d-1)\mu).                            \tag{16}
\]
The power basis changes the field discriminant by the square of the index of \(\mathbb Z[\alpha]\) in \(\mathcal O_K\).
The norm identity follows by multiplying the root differences.
The last inequality is [Mah64, Theorem 1, p. 261, reprint p. 636](../literature/pdf/Mah64--reprint.pdf#page=6) for the monic polynomial \(P\).
Indeed the row \(1,\alpha_i,\ldots,\alpha_i^{d-1}\) of its Vandermonde matrix has Euclidean norm at most \(\sqrt d\max(1,|\alpha_i|)^{d-1}\), so the squared absolute determinant satisfies (16).
The citations in (15) and (16) identify the known bounds proved here.
In particular, by (15), (16) and factorization of the ideal of \(P'(\alpha)\),
\[
 \sum_{\mathfrak p:\ e_{\mathfrak p}>1\ \mathrm{or}\ P'(\alpha)\in\mathfrak p}
                 \log\mathrm N\mathfrak p
 \le 2d(\log d+2\mu).                                                           \tag{17}
\]

<a id="count"></a>
### Counting the remaining large contributions

Fix \(L_0>0\) to be chosen in terms of \(\eta\).
For \(N\) sufficiently large take \(Y=L_0\log N/\log\log N\ge2\).
Let \(\mathcal B\) consist of the integers \(Q<q\le2N\) with one or more of the following properties.

* \(A_q>0\).
* A positive cancellation term \(c_{\mathfrak p,j}\) occurs at \(q\) in (9).
* A positive initial term occurs at \(q\) in (9) with \(e_{\mathfrak p}>1\), \(P'(\alpha)\in\mathfrak p\) or \(p\le Y\).

We claim \(\#\mathcal B\ll_{\kappa,L_0}d\).
The first group has size at most \(d\), and the [unramified cancellations above two](#finite) add at most \(d\).
Every remaining cancellation is ramified and has \(o_{\mathfrak p}\ge q/(2d)>N^\gamma/2\) by (8).
For the initial terms, \(o_{\mathfrak p}=q>Q\).
In both cases
\[
 \log\mathrm N\mathfrak p\ge\log(o_{\mathfrak p}+1)
          \ge(\gamma/2)\log N
\]
for sufficiently large \(N\).
By (17) there are \(O_\kappa(d)\) contributing ideals that are ramified or have a multiple residue root.
For the small primes use
\[
 \sum_{p\le Y}\sum_{\mathfrak p\mid p}\log\mathrm N\mathfrak p
      \le d\sum_{p\le Y}\log p\le dY\log Y\ll_{L_0}d\log N .
\]
Thus these primes supply \(O_{\kappa,L_0}(d)\) contributing ideals as well.
Each ideal supplies at most its initial index and one cancellation index.
This proves the claim without any bound on the depth at a given ideal.

By (12)–(13) we have \(A_q+J_q\le2q\mu\) for \(q>Q\) in the range and large \(N\).
The number of positive multiples of \(q\) up to \(2N\) is at most \(2N/q\).
Hence
\[
 \sum_{N\le n\le2N}\ \sum_{\substack{q\mid n\\q\in\mathcal B}} (A_q+J_q)
        \le4N\mu\,\#\mathcal B .                                                \tag{18}
\]
The inner sum can exceed \(\eta n\mu/3\) for at most \(12\#\mathcal B/\eta\) exponents.

It remains to deal with initial excess at primes \(p>Y\) dividing \(n\).
For every such ideal with \(o_{\mathfrak p}\mid n\), the order also divides \(n/p\) because it is prime to \(p\).
Its initial valuation is at most \(v_{\mathfrak p}(\alpha^{n/p}-1)\).
Therefore the total of these initial excesses is bounded by
\[
 \begin{aligned}
 \sum_{\substack{p\mid n\\p>Y}}\log C_{n/p}
 &\le n\mu\sum_{\substack{p\mid n\\p>Y}}\frac1p
            +d\log2\,\frac{\log(2N)}{\log Y}\\
 &\le n\mu\,\frac{\log(2N)}{Y\log Y}
            +d\log2\,\frac{\log(2N)}{\log Y}.                                   \tag{19}
 \end{aligned}
\]
Here (5) applies at \(n/p\), and the product of the distinct primes in the sum divides \(n\).
In the last line the coefficient of \(n\mu\) tends to \(1/L_0\), and the second term is \(o(n\mu)\) by (13).
Choose \(L_0>6/\eta\), then take \(N\) large enough for (19) to be at most \(\eta n\mu/3\).

In (11), \(W_n(N)\) is a subsum of the nonnegative terms.
After subtracting it, all remaining terms are covered by (14), the inner sum of (18) and the upper bound (19).
These upper bounds may count some of the subtracted terms again.
Nonnegativity makes the overcount harmless, and only the error in (11) can contribute a negative remainder.
The absolute error in (11) together with (14) is at most \(\eta n\mu/3\) for sufficiently large \(N\).
This proves (2) outside the exceptional set counted in (18).
Every threshold on \(N\) used here depends only on \(\kappa,\eta\).
Below their maximum \(N_0\) there are at most \(N_0+1\) integers in the interval, absorbed by increasing \(B_{\kappa,\eta}\).
This also covers small degrees, while (13)–(19) apply without an upper cutoff on \(N\).

<a id="field-cost"></a>
## Field extensions and the height inequality

For a finite extension \(L/K\) of relative degree \(s\), the support of the radical upstairs consists of every prime \(\mathfrak P\) above a contributing \(\mathfrak p\) downstairs.
Writing \(e(\mathfrak P/\mathfrak p)\) and \(f(\mathfrak P/\mathfrak p)\) for the relative indices, we have
\(\sum_{\mathfrak P\mid\mathfrak p} e(\mathfrak P/\mathfrak p) f(\mathfrak P/\mathfrak p)=s\) and
\(\log\mathrm N\mathfrak P=f(\mathfrak P/\mathfrak p)\log\mathrm N\mathfrak p\).
It follows that
\[
 \operatorname{rad}_K(x_n)-\operatorname{rad}_L(x_n)
 =\frac{1}{sd}\sum_{\mathfrak p\mid(\alpha^n-1)}
    \sum_{\mathfrak P\mid\mathfrak p}
       (e(\mathfrak P/\mathfrak p)-1)\log\mathrm N\mathfrak P.
\]
Relative indices are at most the absolute ones, so (15) for \(L\) gives (3).
In particular an extension for which \([L:\mathbb Q]^u(1+\delta_L)=o(H_n)\) can save only \(o(H_n)\) on the radical of this same triple.

The coordinates of \(x_n\) are nonzero and sum to zero.
Two are units, so its radical is \(R_n/d\) and its finite height contribution is zero.
At every embedding the largest absolute coordinate lies between \(\max(1,|\alpha_i|^n)\) and twice this quantity.
Thus \(H_n\le h(x_n)\le H_n+\log2\).
Applying (H) over \(K\) and using (16) gives
\[
 n\mu\le (1+\varepsilon)R_n
          +C_{\varepsilon,u}d^{1+u}(1+\log d+2\mu).                              \tag{20}
\]
Fix \(\rho>0\) and \(0<u<\rho\).
For each fixed \(\varepsilon>0\) the last term divided by \(n\mu\) is
\(O_{\varepsilon,u}(d^{u-\rho}(1+\log d))=o(1)\) when \(H_n\ge d^\rho\).
The lower limit of \(R_n/(n\mu)\) is therefore at least \(1/(1+\varepsilon)\) for every such \(\varepsilon\), and (5) gives the upper bound \(1+(\log2)/H_n\).
This proves (4) without letting the parameters in the constant vary with the field.
For \(n\ge N\ge d^{1+\kappa}\), (13) gives \(H_n\ge 2d^\kappa/\log^3(3d)\ge d^{\kappa/2}\) for large \(d\).
Since \(0\le W_n(N)\le\log C_n-R_n\), (4) and (5) give the asserted conditional bound even at the exceptional exponents of (2).

<a id="gap-test"></a>
## What the power test still requires

Suppose there is a sequence of nonzero integer polynomials with positive total logarithmic measures tending to zero.
Discard an initial segment so that all measures are below \(\log 2\).
The logarithmic measures add under factorization and are nonnegative, so the content has absolute value one and each polynomial has an irreducible factor of positive logarithmic measure.
Choose one such factor per polynomial and take its leading coefficient positive.
The chosen measures still tend to zero.
No chosen factor vanishes at zero, since an irreducible factor divisible by \(X\) would then be \(X\) itself and have logarithmic measure zero.
The leading and absolute constant coefficients are positive integers bounded by the multiplicative measure, hence both equal one.
The roots are nontorsion units of degree at least two, and the degrees tend to infinity by the Voutier bound in (13).

To deduce a gap under (H) by a fixed proportional deficit at polynomially large height, it would suffice to show that **every** such shrinking sequence admits fixed \(\rho>0\), \(0<\theta<1\) and a subsequence with a choice of \(n\) on each row such that
\[
 H_n\ge d^\rho,\qquad R_n\le(1-\theta)n\mu .                                     \tag{21}
\]
Indeed one could choose \((1+\varepsilon)(1-\theta)<1\) and \(0<u<\rho\) in (20).
On a given putative sequence the exact failure of this selection is
\[
 \text{for every }\rho>0,\qquad
 \sup_{n:\ H_n\ge d^\rho}
       \left(1-\frac{R_n}{n\mu}\right)_+\longrightarrow0 ,
 \qquad t_+=\max(t,0).
\]
The supremum involves all positive integer exponents satisfying the height condition.
A positive upper limit for some \(\rho\) permits selection at a smaller positive threshold, and the converse follows from (21).

Since \(\mu\le1\), every witness to (21) has \(n\ge d^{1+\rho}\).
For large \(d\), the interval \([N,2N]\) with \(N\) the largest power of two at most \(n\) satisfies \(N\ge d^{1+\rho/2}\).
Applying (2) with \(\kappa=\rho/2\) and taking \(\eta=\theta/2\) forces \(W_n(N)\ge\theta n\mu/2\) unless the exponent is exceptional.
Conversely \(W_n(N)\ge\theta n\mu\) at the required heights would already give a fixed deficit for large \(d\) by (5) and (10).
The [FM26 comparison, pp. 2–4](../audits/literature/FM26/readme.md#fm26-s8-initial-depth-screen) concerns ideals with initial valuation one, which contribute zero to (1).
Also, on reciprocal inputs the [square in the primitive norm](Yin_C_G0361_v1.md#primitive-inversion-orbits) can arise from two distinct ideals exchanged by inversion, each with valuation one.
Such pairing gives no excess in (1).
Neither comparison is a proof input to (2).
The count does not force (21), exclude adaptive use of exceptional exponents or produce a shrinking sequence.
The unrestricted gap remains undecided by this argument.

## Assessment history

### Decision exceptional-power-count

| Field | Value |
| --- | --- |
| date | 2026-12-15T06:51 |
| status | proved |
| reason | The Archimedean assignment and the valuation recurrence isolate the initial excess at large orders with the stated number of exceptions. The extension estimate is independent of the numerical hypothesis. The application to a radical limit assumes that hypothesis and leaves the selection question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire claim for nontorsion units in the original field, with total measure, multiplicities and all interval quantifiers. |
| statement | [Initial excess](#initial-excess) | Exact filters and weights in (1), uniform absolute error and exceptional count in (2). |
| statement | [Numerical hypothesis](#hypothesis) | Projective conventions, parameter order, uniformity and absence of an exceptional set assumed in (H). |
| statement | [Application](#application) | Unconditional (3), conditional (4) and the uniform consequence for all interval exponents. |
| argument | [Argument](#argument) | Whole proof of (2) by contributions retained at multiples of a common index. |
| argument | [Archimedean part](#archimedean) | (5)–(6), separation, logarithm estimate, fixed assignments and uniformity down to one. |
| argument | [Finite part](#finite) | (7)–(10), individual lifts, ties, binary and ramified cases and weighted remainder. |
| argument | [Decomposition](#decomposition) | (11)–(14), first-index bound, degree range and uniform small-divisor error. |
| argument | [Discriminants](#discriminants) | (15)–(17), trace nullity, power-basis index, derivative and union bound. |
| argument | [Count](#count) | All groups of large indices, multiplicities in (18), primes dividing the exponent in (19), absolute error and bounded real intervals. |
| argument | [Field cost](#field-cost) | Relative indices, discriminant cost, (20), order of limits and all-exponent excess bound under (H). |
| argument | [Gap test](#gap-test) | Factor reduction, (21), exact sequencewise negation, dyadic transfer, converse and remaining obstruction. |
| dependency | [C256 v1, norm](Yin_C_G0256_v1.md#content-versus-ideal-norm) | (1) and (3) for the full ideal norm and the original embeddings. |
| dependency | [C256 v1, lifting](Yin_C_G0256_v1.md#fixed-prime-actual-growth) | Prime-to-\(p\) equality in (8) after multiplication by the ramification index. |
| dependency | [C265 v1, layers](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Individual ideal valuations before taking norms, including repeated reduction. |
| dependency | [C265 v1, critical equality](Yin_C_G0265_v1.md#old-layer-exception-threshold) | (4)–(5) with \(b_j=e u_j\), including the exact tie and first doubling. |
| dependency | [Smy08-U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and absolute height, checked against (2)–(5) on pp. 322–323. |
| dependency | [Vou96-U001](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for (13), growth of the power height and exclusion of bounded degrees. |
| support | [Con26g-U001](../audits/literature/Con26g/Yin_U001.md#con26g-u001) | Attribution of (15), checked against Theorem 4.8 and (4.12) on pp. 11 and 18. |
| support | [Mah64, Theorem 1](../literature/pdf/Mah64--reprint.pdf#page=6) | Attribution of (16) for degree at least two on p. 261, reprint p. 636. |
| support | [Ste13](../audits/literature/Ste13/readme.md#ste13-discovery-screen) | Comparison only with the conjugate normalization and distances in §4, pp. 5–6. |
| support | [Ste77-U001](../audits/literature/Ste77/Yin_U001.md#ste77-imprimitive-bound) | Distinct large-index bound cited in the C265 background, unused in the count. |
| support | [FM26](../audits/literature/FM26/readme.md#fm26-s8-initial-depth-screen) | Definition and direction of the conditional counts on pp. 2–4, with no transfer of their hypotheses. |
| support | [C910 v16](Yin_C_G0910_v16.md#statement) | Scope of the observation problem compared with the marked unit. |
| support | [Sut26](../audits/literature/Sut26/readme.md#edition) | Date and SharpHigherABC section of the retained report for provenance only. |
| support | [ZY26 v1](../literature/pdf/ZY26.pdf#page=11) | Proof of Proposition 6.2 in §6.4 and reference number 5 on p. 12, for the displayed specialization only. |
| support | [Ope26u-U001, equal fields](../audits/literature/Ope26u/Yin_U001.md#equal-field) | Numerical prose for three coordinates, \(b=1\) and vanishing relative term, as a comparison only. |
| support | [Ope26u-U001, conventions](../audits/literature/Ope26u/Yin_U001.md#normalization) | Height and radical formulas for a unit triple, with the last two coordinates interchanged. |
| review | [R1811](../audits/reviews/Yin_R_G1811_v1.md#finding) | Independent whole-proof review of the count, the ramification calculation and the separate conditional test, including the absence of an upper cutoff for the window. |

## Current assessment

[Selected decision](#decision-exceptional-power-count)
