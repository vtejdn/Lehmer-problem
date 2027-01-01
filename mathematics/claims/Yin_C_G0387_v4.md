---
author: Yin
---

# A discriminant bound for the support of returns of small residue order

<a id="origin"></a>
## The question about returns without a witness

I developed this candidate for Sheng Yin on 1 January 2027 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the [test in C387 v3](Yin_C_G0387_v3.md#scope) could obtain enough returns after removing the roots with a bounded cofactor witness.
In the strategy search I proposed counting collisions among the first powers of all the roots, grouped at each prime by their original residue orders.
The coordinating researcher proposed choosing the number of powers in terms of the measure.
This gives a restriction on the support of any proposed lower bound even when the cofactors are unrestricted.

The [single power index estimate](Yin_C_G0904_v57.md#statement) counts local blocks for one exponent, and the [simultaneous residue estimate](Yin_C_G0901_v262.md#sum) uses the discriminant of a polynomial of pair products.
The [local count for a trace generator](Yin_C_G0345_v735.md#local) bounds collisions within disjoint sets of places by the number of possible residue values.
Here one order \(r\) gives at most \(r\) possible values across all the powers together.
A single discriminant bounds the resulting sum over all these orders and all unramified primes.

<a id="statement"></a>
## The support required for a positive mean

Use natural logarithms and the [Haar probability normalization of Den09, arXiv v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(f(X)=a\prod_i(X-z_i)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) deduced from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) is
\[
                 m(f)=\log|a|+\sum_i\log\max(1,|z_i|).
\]
The sum counts all roots with multiplicity.

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(d\ge4\) with constant term one and \(0<\mu=m(P)\le1\).
Write \(\Omega\) for its roots, fix \(\alpha\in\Omega\) and put \(K=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\Omega)\).
Assume \([\mathbb Q(\alpha^a):\mathbb Q]=d\) for every positive integer \(a\).
Set
\[
 T=\lceil\sqrt{d\log d}\rceil,\qquad B=\lfloor d^{1/3}\rfloor,\qquad
 \lambda=\max\{\mu,1/d\},\qquad k=\left\lceil\sqrt{\frac{\log d}{\lambda}}\right\rceil .
\]

At each rational prime \(p\) fix a prime \(\mathfrak P\) of \(L\) above it and use \(v_{\mathfrak P}(p)=1\).
Write \(r_p(\beta)\) for the multiplicative order of the reduction of \(\beta\) and
\[
 N_{p,r}=\#\{\beta\in\Omega:r_p(\beta)=r\},\qquad
 \mathcal I=\{(p,r):p\text{ unramified in }L,\ 1\le r<T,\ N_{p,r}>0\}.
\]
Coincident reductions retain all their original labels.
For unramified \(p\) let \(g_p\) be arithmetic Frobenius at \(\mathfrak P\).
For a root \(\beta\) let \(j\) be the least positive integer for which \(g_p^j\) preserves the pair \(\{\beta,\beta^{-1}\}\) in \(\Omega\).
Define \(\sigma\in\{1,-1\}\) by \(g_p^j\beta=\beta^\sigma\) and put \(q=(p^j-\sigma)/r_p(\beta)\).

A return at exponent \(m\) means \(\beta^m\equiv1\bmod\mathfrak P\).
A [witness as in C387 v3, (10)](Yin_C_G0387_v3.md#returns) consists of integers \(h\ge1,\ 1\le\ell\le B\) and a sign \(\epsilon\) with \(g_p^h\beta=\beta^\epsilon\) and \(p^h-\epsilon\mid\ell m\).
For \(r=r_p(\beta)\), the number \(q\) is a positive integer and
\[
 \beta\text{ returns at }m\text{ without a witness}
 \quad\Longleftrightarrow\quad
 m=rs\text{ for some integer }s\ge1\text{ with }
 \frac{q}{\gcd(q,s)}>B .                                                 \tag{1}
\]
This test includes \(r=1,2\) and applies with any integer \(B\ge1\).

Let \(A_{p,r}(m)\) count the roots of residue order \(r\) at \(p\) returning at \(m\) without a witness, once per root.
For \(\mathcal A\subseteq\mathcal I\) define the weighted mean
\[
 U(\mathcal A)=\frac1{\binom T2}\sum_{m=1}^{T-1}(T-m)
 \sum_{(p,r)\in\mathcal A}(1+v_p(m))A_{p,r}(m)\log p .
\]
Here \(v_p(m)\) is the exponent of \(p\) in \(m\).
Define
\[
 Q(\mathcal A)=\sum_{(p,r)\in\mathcal A}\frac{\log p}{r},\qquad
 E=\sum_{(p,r)\in\mathcal I}\frac{N_{p,r}^2\log p}{r}.
\]
Then with absolute implied constants
\[
 \boxed{\quad E\ll\frac{T^2}{k}\asymp d\sqrt{\lambda\log d},\qquad
 U(\mathcal A)\ll T\min\left\{\sqrt\lambda,\sqrt{\frac{Q(\mathcal A)}k}\right\}.\quad}       \tag{2}
\]
For \(M>0\) one also has
\[
 U\big(\{(p,r)\in\mathcal I:N_{p,r}\ge M\}\big)\ll\frac{T^2}{kM}.          \tag{3}
\]
In particular there is an absolute constant \(C>0\) such that for any \(b>0\), possibly depending on the polynomial,
\[
 U(\mathcal A)\ge bT
 \quad\Longrightarrow\quad
 Q\big(\{(p,r)\in\mathcal A:N_{p,r}\le CT/(bk)\}\big)\gg b^2 k .         \tag{4}
\]
The bounds (2)–(4) hold also when every return is counted with the same weight, irrespective of witnesses.

For any \(P\) as above, any cutoff \(Y\ge1\) and all \(m,r\ge1\) define
\[
 C_m=|N_{K/\mathbb Q}(\alpha^m-1)|,\quad
 D_r=|N_{K/\mathbb Q}\Phi_r(\alpha)|,\quad
 D_r^*=\prod_{\substack{p>Y\\p\nmid r}}p^{v_p(D_r)} .
\]
Thus \(D_r^*\) retains the full valuations of the primitive prime ideals above primes greater than \(Y\), allowing ramification.

For the [Salem family of C162 v3](Yin_C_G0162_v3.md#statement) write \(P=S\), let \(\theta>1\) solve \(\theta^3-\theta-1=0\) and take \(Y=\lfloor c(\log d)^{1/5}\rfloor\) with the fixed small \(c>0\) there.
Writing \(\varphi\) for Euler's totient, we have on this family
\[
 \sum_{r<T}\frac{|\log D_r^*-\mu\varphi(r)|}{r}=o(T),\qquad
 \sum_{r<T}\frac{\log(D_r/D_r^*)}{r}=o(T).                               \tag{5}
\]
In particular
\[
 \begin{aligned}
 \binom T2^{-1}\sum_{m<T}(T-m)\log C_m
    &=\left(\frac{\log\theta}{3}+o(1)\right)T,\\
 \sum_{T/3<r\le T/2}\log D_r^*
    &=\left(\frac{5\log\theta}{12\pi^2}+o(1)\right)T^2 .                 \tag{6}
 \end{aligned}
\]
All order and exponent sums start at one unless indicated otherwise.

<a id="witness"></a>
## The least multiplier at a return

The [decomposition group calculation in C933 v5](Yin_C_G0933_v5.md#orbits) gives transitivity on primes above \(p\) and decomposition group order \(ef\), with ramification index \(e\) and residue degree \(f\) in \(L\).
The map to the Galois group of the residue field over \(\mathbb F_p\) is surjective by [The26b, Tags 09EC and 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001).
This latter group has order \(f\), so for \(e=1\) there is a unique lift of \(x\mapsto x^p\) in the decomposition group.
Conjugation transports the count to any other choice of \(\mathfrak P\).
The decomposition group calculation and the normalized valuation convention use the number field inputs at the inspection scope recorded there.

The roots are nontorsion units by irreducibility and positive measure.
In particular \(\beta\ne\beta^{-1}\) in characteristic zero, so the sign at the first return of the pair is unique even if the two reductions coincide.
Since \(g_p^j\) acts by the \(p^j\)-th power on residues, \(r\mid p^j-\sigma\).
Every possible \(h\) in a witness is \(tj\) with \(t\ge1\), and the corresponding sign is \(\sigma^t\) since \(g_p\) commutes with inversion.
Now \(p^j-\sigma\mid p^{tj}-\sigma^t\), and the choice \(h=j\) itself is available.
When \(m=rs\), the least possible positive multiplier \(\ell\) is therefore the least one with \(q\mid\ell s\), namely \(q/\gcd(q,s)\).
This proves (1) without identifying the cycle length on the original pairs with a period of their residues.
It also shows that the roots contributing at least once for \(r<T\) are exactly those with \(q>B\), by taking \(s=1\).

<a id="orders"></a>
## Norms and the weights of exact orders

Use \(C_m,D_r\) as above for an arbitrary \(P\) in the statement.
They are positive integers and \(C_m=\prod_{r\mid m}D_r\) by cyclotomic factorization.
At an unramified prime each root of residue order \(r\) contributes at least one to \(v_p(D_r)\) in the sum over the original labels.
Indeed \(p\nmid r\), and among the factors of \(\beta^r-1\) only \(\Phi_r(\beta)\) vanishes after reduction.
This is the initial layer of [C265 v1, (2)–(3)](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers).
The integer value group for the chosen valuation at an unramified prime gives \(v_p(D_r)\ge N_{p,r}\), including when \(p\) divides the index of \(\mathbb Z[\alpha]\) in the ring of integers.
Thus \(\mathcal I\) is finite.

Use [C147 v6, (1)](Yin_C_G0147_v6.md#harmonic) with power one, cutoff \(T\) and determinant size \(J=\lceil 2T/\sqrt{\lambda}\rceil\).
We have \(J\ge2T\) and \(\log J\ll\log d\) since \(1/d\le\lambda\le1\).
Consequently
\[
 \sum_{(p,r)\in\mathcal I}\frac{N_{p,r}\log p}{r}
 \le\sum_{r\le T}\frac{\log D_r}{r}
 \le\frac{4d\log J}{J}+\frac43\mu J\ll T\sqrt{\lambda}.                  \tag{7}
\]

Put
\[
 w_T(n)=\binom T2^{-1}\sum_{\substack{1\le m<T\\n\mid m}}(T-m).
\]
Then \(w_T(n)\le1/n\) since each multiple \(m\) ends a disjoint block of \(n\) consecutive integers with weights at least \(T-m\).
For a root of order \(r\) count all multiples of \(r\) and use the [divisibility expansion of C376 v2](Yin_C_G0376_v2.md#automatic-lift-average-capacity).
As \(p\nmid r\), its total weight before multiplication by \(\log p\) is
\[
 \binom T2^{-1}\sum_{\substack{1\le m<T\\r\mid m}}(T-m)(1+v_p(m))
   =\sum_{i\ge0}w_T(rp^i)\le\frac{p}{(p-1)r}\le\frac2r .                \tag{8}
\]
This calculation uses only the residue order and works for each original label.
In particular \(U(\mathcal A)\le2\sum_{\mathcal A}N_{p,r}\log p/r\), which gives the first bound for \(U\) in (2) by (7).

<a id="powers"></a>
## Collisions across the first powers

For each \(1\le a\le k\) let \(P_a\) be the monic minimal polynomial of \(\alpha^a\).
By full degree its roots are the \(d\) distinct values \(\beta^a\) for \(\beta\in\Omega\), and \(m(P_a)=a\mu\).
The \(P_a\) are pairwise coprime by these distinct measures, as in the [mixed resultant comparison of C147 v279](Yin_C_G0147_v279.md#transfer).
Thus \(F_k=\prod_{a=1}^k P_a\) is squarefree of degree \(kd\) with \(m(F_k)=k(k+1)\mu/2\).
The [polynomial discriminant inequality of Smy08, §9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation), with its Vandermonde proof checked there, gives
\[
 \log|\operatorname{disc}F_k|
       \le kd\log(kd)+(kd-1)k(k+1)\mu .                                 \tag{9}
\]

At a fixed unramified \(p\), group the roots of \(F_k\) by the order of the reduction of their original base \(\beta\).
For each \(r<T\) this gives \(kN_{p,r}\) distinct labels \((a,\beta)\) with reductions \(\overline{\beta^a}\) among the \(r\)-th roots of unity.
If \(n_x\) counts the labels reducing to \(x\) in this group, then
\[
 \sum_{x^r=1} n_x(n_x-1)\ge \frac{k^2N_{p,r}^2}{r}-kN_{p,r}
\]
by Cauchy–Schwarz.
Each ordered pair counted on the left contributes at least one to \(v_p(\operatorname{disc}F_k)\) because the roots lie in \(L\) and \(p\) is unramified there.
The squared differences in the discriminant account for the two possible orders of each pair.
Groups for different \(r\) have disjoint labels even if some powers in different groups reduce to the same value.
All unused differences have nonnegative valuation.

Sum over the orders and then over the unramified primes with weights \(\log p\).
Since \(\operatorname{disc}F_k\) is a nonzero integer, the total contribution is at most \(\log|\operatorname{disc}F_k|\).
Applying (9) and dividing by \(k^2\) yields
\[
 E\le \frac{d\log(kd)}{k}+d(k+1)\mu
             +\frac1k\sum_{(p,r)\in\mathcal I}N_{p,r}\log p .             \tag{10}
\]
The last sum before division by \(k\) is \(O(T^2\sqrt\lambda)\) by (7).
Our choice of \(k\) balances \((\log d)/k\) and \(k\lambda\) up to absolute factors.
Indeed \(k\le2\sqrt{d\log d}\), so \(\log(kd)\ll\log d\), and \(k^2\lambda\le4\log d\).
This gives \(E\ll T^2/k\).

<a id="support"></a>
## How the mean depends on its support

By (8) and Cauchy–Schwarz,
\[
 U(\mathcal A)\le 2\sqrt{E Q(\mathcal A)} .
\]
On \(N_{p,r}\ge M\) the inequality \(N_{p,r}\le N_{p,r}^2/M\) bounds the contribution by \(2E/M\).
This proves (2) and (3).
Choose \(M=CT/(bk)\) with an absolute \(C\) large enough for (3) to give at most \(bT/2\).
When \(U(\mathcal A)\ge bT\), at least \(bT/2\) must then come from the remaining pairs, proving (4).
The proof used all returns as an upper estimate throughout.

For a fixed \(b>0\), a mean at least \(bT\) would therefore require
\[
 \sum_{\substack{(p,r)\in\mathcal A\\N_{p,r}\le C_b\sqrt{d\lambda}}}
            \frac{\log p}{r}\gg_b\sqrt{\frac{\log d}{\lambda}} .         \tag{11}
\]
For \(U\) one may first discard pairs for which no root has \(q>B\).
Along any sequence with \(\mu\to0\) and \(d\to\infty\), the required right side in (11) grows faster than \(\sqrt{\log d}\), and the cutoff is \(o(\sqrt d)\).
The term \(T\sqrt\lambda\) in (2) already gives \(U(\mathcal I)=o(T)\) on that sequence.
The dependence on the support also applies at smaller scales.
For example \(Q(\mathcal A)=o(\lambda k)\) forces \(U(\mathcal A)=o(T\sqrt\lambda)\), and by (3) the same conclusion holds for all pairs with \(N_{p,r}\ge M\) if \(M/\sqrt d\to\infty\).

<a id="salem"></a>
## The complete cyclotomic norms in the Salem family

In [C162 v3, (3)](Yin_C_G0162_v3.md#choice) the polynomial is
\[
  S=F/H,\qquad F=X^n f-g,\quad n=d+1,\quad
  f=X^3-X-1,\quad g=1-X^2-X^3,\quad H=(X+1)(X^3-1).
\]
We use the [irreducibility, degree preservation and exterior root limit](Yin_C_G0162_v3.md#salem) proved there.
In particular \(\mu=m(S)=m(F)\to\log\theta\) from below.
The polynomial \(F\) has coefficient length six and degree \(d+4\le T^2\) for large \(d\).
Apply [C147 v11, (1)](Yin_C_G0147_v11.md#orders) to \(F\) with length bound six, \(M=T,\ A=2,\ \epsilon=1/2\).
This use of the moving exponent estimate retains its [source and applicability limits](../audits/reviews/Yin_R_G1263_v1.md#finding).
For \(r\ge4\), \(F\) is nonzero at every primitive \(r\)-th root since \(H\) has zeros of orders \(1,2,3\) and \(S\) has no torsion root.
By the [resultant product formula](../audits/literature/JT26/Yin_U001.md#polynomial-conventions),
\[
 \sum_{4\le r<T}\frac{\left|\log|\operatorname{Res}(\Phi_r,F)|-\mu\varphi(r)\right|}{r}=o(T).
\]
Indeed the \(O(T^{1/2})\) exceptional orders contribute \(O(1)\) each by integrality and the length bound.
The remaining terms are \(O(T^{-\delta})\) each for some fixed \(\delta>0\).

For \(r\ge4\) and any zero \(\xi\) of \(H\), the product of \(\Phi_s(\xi)\) over \(s\mid r\) with \(\Phi_s(\xi)\ne0\) is \(\xi^r-1\) if \(\xi^r\ne1\).
Otherwise it is \(r\xi^{r-1}/\Phi_t'(\xi)\) by differentiating \(X^r-1\), where \(t\) is the order of \(\xi\).
Group the zeros of \(H\) by their common order \(t\).
For each group the omitted factor, if present, has index \(t\) throughout the group.
Each retained index gives a nonzero integer product over the group, so the absolute value of the product at index \(r\) is bounded by the product of all the retained absolute values.
Multiplication over the four zeros gives \(1\le|\operatorname{Res}(\Phi_r,H)|\ll r^4\).
The resulting error after division by \(r\) and summation is \(O(\log^2 T)\).
The coefficient bound in C162 v3 gives \(|S(z)|\le d+1\) on the unit circle, so \(0\le\log D_r\le\varphi(r)\log(d+1)\) for \(r=1,2,3\).
Since \(|\operatorname{Res}(\Phi_r,S)|=D_r\), we have proved
\[
                    \sum_{r<T}\frac{|\log D_r-\mu\varphi(r)|}{r}=o(T).   \tag{12}
\]

<a id="primitive"></a>
## Removing the small primes and the higher cyclotomic layers

We use the [exact primitive ideal factorization in C265 v1](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers).
At a fixed \(p\) the layers over a residue order \(s\) occur at \(r=sp^i\), \(i\ge0\), with \(p\nmid s\).
The initial layer uses the valuations of \(\beta^s-1\) for the roots of order \(s\).
The later layers use the successive increments of \(v_{\mathfrak P}(\beta^{sp^i}-1)\) on these roots.
These valuations sum over the original labels with \(v_{\mathfrak P}(p)=1\), including at ramified primes.
In particular \(p\nmid r\) selects the primitive ideals at \(r\).
A rational prime may occur for other orders through other ideals.

For \(p\le Y\) the [small prime construction](Yin_C_G0162_v3.md#choice) gives squarefree reduction and unramifiedness in \(L\).
For a root \(\beta\) of residue order \(s\) put \(\gamma=g_p\beta\).
By the [two local signs in C162 v3](Yin_C_G0162_v3.md#unit-depth) at the power \(p\),
\[
 v_{\mathfrak P}(\beta^p-\gamma)=1,\qquad
 v_{\mathfrak P}(\beta^2+\gamma)=1\quad\text{if }p=2 .
\]
Raising the matching units \(\beta^p,\gamma\) to \(s\) preserves the valuation of their difference because the quotient of differences reduces to \(s\bar\gamma^{s-1}\ne0\).
At two the same applies to \(\beta^2,-\gamma\), with \(s\) odd.
Since \(v_{\mathfrak P}(\beta^{ps}-1)\ge2\) by the binomial theorem, subtraction gives \(v_{\mathfrak P}(\gamma^s-1)=1\), and at two also \(v_{\mathfrak P}(\gamma^s+1)=1\).
Frobenius permutes the roots of order \(s\), so this gives initial depth one on every label and increment one at the first squaring at two.
All further increments are one by [C265 v1, (4)–(5)](Yin_C_G0265_v1.md#old-layer-exception-threshold), as are all increments at odd \(p\le Y\).
Thus \(v_p(D_{sp^i})=N_{p,s}\) for \(p\le Y,\ p\nmid s,\ i\ge0\).
Summing the weights \(1/(sp^i)\) over \(i\ge0\) gives at most \(2/s\).
The [good prime bound of C376 v2, (3)](Yin_C_G0376_v2.md#good-prime-short-order-capacity) gives
\[
 \sum_{p\le Y}\log p\sum_{r<T}\frac{v_p(D_r)}r
 \le 2\sum_{p\le Y}\log p\sum_{s<T}\frac{N_{p,s}}s
 \ll \sqrt d\,Y\log Y=o(T).                                              \tag{13}
\]

For larger primes we need only \(i\ge1\).
The identity
\[
 X f F'-(n f+Xf')F=nfg+X(f'g-fg')
\]
bounds the multiplicity of every geometric root of \(\bar S\) by seven at every prime.
Indeed the right side has degree at most six and constant term \(-n\).
When \(p\mid n\) its linear coefficient is \(-1\) modulo \(p\).
A root of multiplicity \(a\) of \(\bar F\) forces multiplicity at least \(a-1\) on this nonzero right side, and \(S\mid F\).

There are at most \(s\) distinct residues of order \(s\), each with at most seven labels, so \(N_{p,s}\le7s\).
The [individual root field bound in C901 v260](Yin_C_G0901_v260.md#discriminant) gives ramification index at most seven for each root field at \(p\).
For large \(d\), \(p>Y\) implies \(p-1>7\).
The [increment criterion in C265 v1, (5)](Yin_C_G0265_v1.md#old-layer-exception-threshold) then gives \(v_p(D_{sp^i})=N_{p,s}\) for \(p\nmid s,\ i\ge1\).
The criterion uses the ramification index in the individual root field, since \(\beta^{sp^i}-1\) belongs to that field.
We obtain
\[
 \begin{aligned}
 \sum_{p>Y}\log p\sum_{\substack{r<T\\p\mid r}}\frac{v_p(D_r)}r
 &\le 7\sum_{p>Y}\log p\sum_{i\ge1}\frac1{p^i}
                                    \sum_{1\le s<T/p^i}1\\
 &\le 7T\sum_{p>Y}\frac{\log p}{p^2-1}=o(T).
 \end{aligned}                                                          \tag{14}
\]
The series converges even when summed over all integers greater than one, and \(Y\to\infty\).
Equations (12)–(14) prove (5).

<a id="means"></a>
## The arithmetic mass in the two windows

From the cyclotomic factorization,
\[
 \binom T2^{-1}\sum_{m<T}(T-m)\log C_m
    =\sum_{r<T}w_T(r)\log D_r
    =\sum_{r<T}w_T(r)\log D_r^*+o(T)
    =\mu\sum_{r<T}w_T(r)\varphi(r)+o(T)
\]
by (5) and \(w_T(r)\le1/r\).
The last sum without \(\mu\) is \((T+1)/3\) since \(\sum_{r\mid m}\varphi(r)=m\) counts the \(m\)-th roots of unity and \(\sum_{m<T}(T-m)m=T(T^2-1)/6\).
On \(T/3<r\le T/2\) the total absolute error in replacing \(\log D_r^*\) by \(\mu\varphi(r)\) is at most \(T\) times the first sum in (5).
Applying the [summatory totient estimate in C147 v13](Yin_C_G0147_v13.md#prefix) at the two endpoints gives \(3(1/4-1/9)T^2/\pi^2+O(T\log T)\) for the sum of \(\varphi(r)\).
This proves (6).

<a id="scope"></a>
## Consequences for the proposed lower bound

For a return of order \(r\mid m\) at an unramified prime, the initial valuation is at least one.
The [local increments in C265 v1, (4)](Yin_C_G0265_v1.md#old-layer-exception-threshold) give depth at least \(1+v_p(m)\), also at two.
Thus the [common exponent argument of C387 v3](Yin_C_G0387_v3.md#norms) gives
\[
 U(\mathcal I)\le\binom T2^{-1}\sum_{m<T}(T-m)\log C_m
       \le\frac{d\log T}{T-1}+\frac{T+1}{3}\mu .                         \tag{15}
\]
The second inequality uses the determinant in [C147 v6](Yin_C_G0147_v6.md#harmonic) at size \(T\) before dropping factors, with [Dub01, §3, printed p. 283 checked in R1255](../audits/reviews/Yin_R_G1255_v1.md#finding).
On the Salem family even the middle expression divided by \(T\) tends to \((\log\theta)/3<1/2\).
Thus the threshold in C387 v3 fails under the general hypotheses of the present statement, even with one exterior root and \(1<\exp(m(S))<\theta\).
The limiting logarithmic measure is positive, so this family cannot serve as a shrinking sequence of strict records.

The [split prime comparison in Ope26ah, Paper VII.B, Theorem 1.1, pp. 2–3](../audits/literature/Ope26ah/readme.md#specialization) motivates one test.
Take all pairs in \(\mathcal I\) with \(T/3<r\le T/2\) for which \(p\) splits completely in \(L\) and \(p\nmid\operatorname{disc}P\), and call this set \(\mathcal A\).
All \(d\) reductions are distinct in \(\mathbb F_p^\times\), so \(p-1\ge d\).
Here \(j=1,\ \sigma=1\) and \(BT=o(d)\), so for large \(d\) one has \(p-1>BT\).
Every return at \(m<T\) then has no witness.
At \(m=r\) the normalized weight is at least \(1/(T-1)\) since \(r\le T/2\).
Combining this contribution with the upper bound (8) gives
\[
 \frac1{T-1}\sum_{\mathcal A}N_{p,r}\log p
 \le U(\mathcal A)\le \frac6T\sum_{\mathcal A}N_{p,r}\log p .             \tag{16}
\]
Thus a positive multiple of \(T\) from this set requires a positive multiple of \(T^2\) in the indicated sum.
On the Salem family (6) computes the larger sum of primitive logarithmic norms over those orders with full valuations and arbitrary splitting above \(Y\).
It gives no lower bound for the portion in (16).
The specialization comparison starts with permitted split primes and diagrams.
An implication forcing this many actual returns as the field varies remains unsupported.

By [C933 v35, (9) and the descent there](Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies a sequence of strict degree records with \(d\to\infty\), \(\mu\to0\) and eventually all the hypotheses above.
That reduction includes the leading coefficient and uses [Smy71, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) for reciprocity at small measure.
The first term on the right of (15) is \((1/2+o(1))T\).
Forcing \(U(\mathcal I)\ge(1/2+\eta)\sqrt{d\log d}\) for fixed \(\eta>0\) along such a sequence would give \(\mu\ge3\eta-o(1)\).
Even a fixed positive lower bound for \(U(\mathcal I)/T\) would contradict (7)–(8) on that sequence.
The discriminant estimate restricts where a lower bound could come from and supplies no such lower bound.

## Assessment history

### Decision support-of-nonautomatic-returns

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:07 |
| status | proved |
| reason | I accept (1) through (16) after R3175 and R3176. The least witnessing multiplier is computed from the original orbit on inverse pairs. The discriminant of one squarefree product counts all labels of a given residue order at each unramified prime even when some reductions coincide. The Salem calculation removes the old layers at their actual depths. It retains the full primitive valuations and proves no lower bound for completely split primes or for shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C387 v4](#statement) | The sparse support necessary for a large weighted return sum and the full-valuation comparison on the C162 family. |
| argument | [First witness](#witness) | Exact condition using the cycle in the original orbit. |
| argument | [Order sums](#orders) | Weights of returns and the first moment. |
| argument | [Simultaneous powers](#powers) | Optimized discriminant bound without a good-index assumption. |
| argument | [Required support](#support) | The large-multiplicity exclusion and the remaining weight. |
| argument | [Family inputs](#salem) | Exceptional orders and the six-term polynomial. |
| argument | [Primitive part](#primitive) | Full valuations after excluding small primes and old layers. |
| argument | [Two windows](#means) | The weighted norm and the primitive order interval. |
| argument | [Limitations](#scope) | The split-prime test and strict record hypotheses. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [C387 v3](Yin_C_G0387_v3.md#returns) | Definition of a witness and the valuation floor. |
| dependency | [C387 v3](Yin_C_G0387_v3.md#norms) | Common-exponent weighted comparison. |
| dependency | [C387 v3](Yin_C_G0387_v3.md#scope) | The threshold being tested. |
| dependency | [C933 v5](Yin_C_G0933_v5.md#orbits) | Decomposition groups in the splitting field. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Lifting arithmetic Frobenius. |
| dependency | [C265 v1](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Initial orders and local layers. |
| dependency | [C265 v1](Yin_C_G0265_v1.md#old-layer-exception-threshold) | Valuation increments and their threshold. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | The determinant bound at the two specified sizes. |
| dependency | [C376 v2](Yin_C_G0376_v2.md#automatic-lift-average-capacity) | Counting divisibility with multiplicities. |
| dependency | [C147 v279](Yin_C_G0147_v279.md#transfer) | Coprimality of full-degree powers. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant bound by degree and measure. |
| dependency | [C162 v3](Yin_C_G0162_v3.md#statement) | The family and its range. |
| dependency | [C162 v3](Yin_C_G0162_v3.md#choice) | Small primes and the six-term parent. |
| dependency | [C162 v3](Yin_C_G0162_v3.md#salem) | Degree preservation and root limit. |
| dependency | [C162 v3](Yin_C_G0162_v3.md#unit-depth) | Local signs and initial depths. |
| dependency | [C147 v11](Yin_C_G0147_v11.md#orders) | Moving exponents with bounded length. |
| dependency | [R1263](../audits/reviews/Yin_R_G1263_v1.md#finding) | Source restrictions for the sampling estimate. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The product formula for resultants. |
| dependency | [C376 v2](Yin_C_G0376_v2.md#good-prime-short-order-capacity) | Small-prime contribution. |
| dependency | [C901 v260](Yin_C_G0901_v260.md#discriminant) | Ramification of the individual root fields. |
| dependency | [C147 v13](Yin_C_G0147_v13.md#prefix) | Summatory totient estimate. |
| dependency | [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding) | Source scope for the determinant estimate. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record reduction. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity at small measure. |
| support | [C904 v57](Yin_C_G0904_v57.md#statement) | Comparison with a single power. |
| support | [C901 v262](Yin_C_G0901_v262.md#sum) | The pair product bound. |
| support | [C345 v735](Yin_C_G0345_v735.md#local) | Local collisions in a trace generator. |
| support | [Ope26ah](../audits/literature/Ope26ah/readme.md#specialization) | Motivation for the split-prime test. |
| review | [R3175](../audits/reviews/Yin_R_G3175_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3176](../audits/reviews/Yin_R_G3176_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-support-of-nonautomatic-returns)
