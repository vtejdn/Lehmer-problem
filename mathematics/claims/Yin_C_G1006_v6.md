---
author: Yin
---

# Rational and integral weights at roots of unity from congruences and two circle bounds

<a id="origin"></a>
## Recovering multiplicities when the orders grow

On 31 December 2026 UTC I developed this candidate proof for Sheng Yin on delegation from the main agent under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
For the [recovery question in S72](../strategies/Yin_S_G0072.md#late), a separate strategy delegate proposed combining exterior Poisson estimates with projection of periodic sequences, a subgroup argument and descent on the orders.
This project deduction isolates the case of roots of unity in the [question about weights in C1006 v4](Yin_C_G1006_v4.md#limits).
The [prime congruences in C1006 v3](Yin_C_G1006_v3.md#primes) and the [formal factorization in C1004 v2](Yin_C_G1004_v2.md#classes) give related uses of integer coefficients.
All hypotheses on the rational function are stated below and the argument uses no other Claim as a premise.

The first circle bounds every weight, which lets the congruences force a small index for the subgroup fixing the weights of the largest nonconstant order.
An average over that order then suffices to rule out a proper subgroup.
The second circle gives the required average for large orders, and removing these orders improves the first estimate until the argument reaches every remaining order.

<a id="statement"></a>
## Constancy on primitive roots and the additional integrality conclusion

Let \(d\to\infty\), use natural logarithms and put
\[
 L=\log d,\qquad \tfrac12<a<\tfrac47,\qquad B=\lceil d^a\rceil,
 \qquad X\ge c\,d/(BL)
\]
with \(a,c\) fixed and \(c>0\).
Write \(\mathrm e(t)=\exp(2\pi i t)\), \(\zeta_n=\mathrm e(1/n)\), \(\Gamma_n=(\mathbb Z/n\mathbb Z)^\times\) and \(\varphi(n)=|\Gamma_n|\), with the trivial group for \(n=1\).
For each \(d\) let \(\mathcal N\) be a finite set of positive integers and let \(\Omega\) be the union of the complete sets of primitive \(n\)-th roots for \(n\in\mathcal N\).
Suppose
\[
 \sum_{n\in\mathcal N}\varphi(n)\le 2B,\qquad
 C(z)=\sum_{\zeta\in\Omega} c_\zeta\frac{z}{\zeta-z}
       \in\mathbb Q(z),\qquad c_\zeta\in\mathbb Q(\zeta),
\]
where \(\sigma(c_\zeta)=c_{\sigma(\zeta)}\) for every embedding over \(\mathbb Q\).
Let \(t_j=[z^j]C\) and assume
\[
 t_j\in\mathbb Z,\qquad t_{pj}\equiv t_j\pmod p
       \qquad(j\ge1,\ p\le X\text{ prime}).                         \tag{1}
\]
On \(\mathbb R/\mathbb Z\) use probability measure \(dt\).
For a fixed \(C_0\), some \(y_0\asymp L^2/\sqrt d\) and a measurable set \(E\) of measure \(|E|\ll BL/d\), assume
\[
 \max_t |C(e^{-y_0}\mathrm e(t))|\le d^{C_0},\qquad
 |C(e^{-1/B}\mathrm e(t))|\le d^{C_0}\quad(t\notin E).               \tag{2}
\]
The implied constants are uniform in \(d\).

Then for all sufficiently large \(d\) there are rational numbers \(b_n\) such that
\[
               c_{\zeta_n^u}=b_n\qquad(n\in\mathcal N,\ u\in\Gamma_n).
\]
If, in addition, the formal series
\[
        U(z)=\exp\left(-\sum_{j\ge1}t_jz^j/j\right)
\]
has integer coefficients through some degree \(J\gg d/L\), then all \(b_n\) are integers for sufficiently large \(d\).
In that case there are integers \(e_m\), supported on \(m\ll BL\), with
\[
        U(z)=\prod_{m\ge1}(1-z^m)^{e_m},\qquad
        C(z)=-zU'(z)/U(z),\qquad b_n=\sum_{n\mid m} e_m .             \tag{3}
\]

<a id="orders"></a>
## Proof and bounds on the orders

We may assume \(\mathcal N\ne\varnothing\), since the empty sum gives \(U=1\).
For \(|z|<1\) the finite sum of geometric series converges absolutely and gives \(t_j=\sum_{\zeta\in\Omega}c_\zeta\zeta^{-j}\) for \(j\ge1\).
Thus the sequence has period \(T=\operatorname{lcm}_{n\in\mathcal N}n\).
The \(i\)-th smallest distinct prime divisor of \(n\) is at least \(i+1\), so with \(\omega(n)\) distinct prime divisors,
\[
 \frac n{\varphi(n)}=\prod_{p\mid n}\frac p{p-1}
 \le 1+\omega(n)\le 1+\log_2 n .
\]
First \(n\ll B\sqrt n\) for every \(n\in\mathcal N\), which gives \(\log(2n)\ll L\).
Consequently
\[
        \sum_{n\in\mathcal N}n\ll BL,\qquad
        \max_{n\in\mathcal N} n\ll BL.                               \tag{4}
\]

The cyclotomic field description used below is recorded in [Bel17, author notes of 12 April 2017, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
For completeness, if \(F\) is the minimal polynomial of a primitive \(q\)-th root \(\alpha\), write \(x^q-1=FG\) with monic integer factors, since their coefficients are rational and are algebraic integers as signed symmetric sums of roots of unity.
For a prime \(p\nmid q\), if \(\alpha^p\) were a root of \(G\), then \(F\mid G(x^p)\).
Reduction modulo \(p\) would give \(\bar F\mid \bar G^p\), impossible since \(x^q-1\) is squarefree there.
Applying the same argument to each successive primitive root of \(F\) and factoring any positive representative of a unit modulo \(q\) shows that every primitive root is conjugate to \(\alpha\).
All conjugates have order \(q\), so the embeddings of \(\mathbb Q(\zeta_q)\) are exactly the substitutions \(\zeta_q\mapsto\zeta_q^u\) for \(u\in\Gamma_q\).
In particular a constant weight on a complete order is rational.

<a id="poisson"></a>
## Estimating one weight from a circle

For \(\mathcal A\subseteq\mathcal N\) use \(\Omega_{\mathcal A}\) for its roots, \(b=|\Omega_{\mathcal A}|\) and \(C_{\mathcal A}\) for the corresponding sum.
Put \(\log^+x=\log\max(1,x)\) for \(x\ge0\).
For \(y>0\) set \(R=e^{-y}\), \(P_y(t)=(1-R^2)/|1-R\mathrm e(t)|^2\) and \(f_y(t)=\log^+|C_{\mathcal A}(R\mathrm e(t))|\).
For \(\zeta=\mathrm e(v)\in\Omega_{\mathcal A}\) we have
\[
 \log^+|c_\zeta|
 \le by+\sum_{\substack{\eta\in\Omega_{\mathcal A}\\\eta\ne\zeta}}
       \log\left(1+\frac{2y}{|\zeta-\eta|}\right)
       +\int P_y(t-v)f_y(t)\,dt.                                     \tag{5}
\]
Indeed,
\[
 G(z)=C_{\mathcal A}(z)
           \prod_{\eta\in\Omega_{\mathcal A}}\frac{z-\eta}{z-R^2\eta}
\]
is regular on \(|z|\ge R\), including infinity, after cancellation at the roots.
On \(|z|=R\) one has \(|z-R^2\eta|=R|z-\eta|\), so \(\log^+|G(R\mathrm e(t))|\le by+f_y(t)\).

To see the comparison inside the inverted disk, put \(g(t)=by+f_y(t)\) and for \(|w|<1\) form
\[
 A(w)=\int\frac{\mathrm e(-t)+w}{\mathrm e(-t)-w}\,g(t)\,dt .
\]
Its power series converges locally uniformly by geometric expansion.
At \(w=r\mathrm e(-v)\) the real part averages \(g\) with kernel \((1-r^2)/|1-r\mathrm e(t-v)|^2\).
This kernel has integral one by the same expansion and tends uniformly to zero away from \(t=v\) as \(r\uparrow1\).
Continuity of \(g\) thus gives uniform convergence of the averages to \(g(v)\).
The maximum modulus principle on disks of radii tending to one gives \(|G(R/w)\exp(-A(w))|\le1\), with the value at zero given by continuity.
Indeed a nonconstant analytic function cannot attain its maximum modulus in the interior, since on a small circle around such a point the mean square modulus exceeds the central square modulus by the sum of the squared nonconstant Taylor coefficients weighted by the corresponding even powers of the radius.
Taking \(w=R/\zeta\) bounds \(\log^+|G(\zeta)|\) by \(by+\int P_y(t-v)f_y(t)\,dt\), since the majorant is nonnegative.
Finally
\[
 |c_\zeta|=|G(\zeta)|(1-R^2)
      \prod_{\substack{\eta\in\Omega_{\mathcal A}\\\eta\ne\zeta}}
           \frac{|\zeta-R^2\eta|}{|\zeta-\eta|}.
\]
Using \(1-R^2\le\min(1,2y)\) proves (5).

<a id="spacing"></a>
## A uniform bound from the first circle

For \(0<w\le1\) every arc of normalized length \(w\) contains at most
\[
           O\big(1+BLw+(BL)^{2/3}w^{1/3}\big)                         \tag{6}
\]
roots from \(\Omega\).
Indeed reduced fractions with denominator at most \(Z\ge1\) are separated modulo one by at least \(Z^{-2}\), giving at most \(1+Z^2w\) such points in an arc.
Orders \(m>Z\) contribute at most \(1+mw\) each by the full grid of \(m\)-th roots.
By (4) their total is \(O(BL/Z+BLw)\).
Take \(Z=(BL/w)^{1/3}\).

More generally suppose an arc count is \(O(1+U_1 w+U_2 w^{1/3})\) with \(U_1,U_2\ge0\).
The distance sum in (5) at \(y=y_0\) is
\[
                      O\big(L(1+U_1 y_0+U_2 y_0^{1/3})\big).
\]
In fact chord distance lies between four and \(2\pi\) times distance modulo one in turns.
Distinct points have chord distance \(\gg (BL)^{-2}\) by (4), so each term at distances at most \(y_0\) is \(O(L)\).
On \(2^i y_0<|\zeta-\eta|\le2^{i+1}y_0\) with \(i\ge0\), the summand is \(O(2^{-i})\) and the arc count applies with length \(O(2^i y_0)\), capped at one.
There are \(O(L)\) nonempty ranges and each contributes \(O(1+U_1 y_0+U_2 y_0^{1/3})\).

Put
\[
          \delta=a-\tfrac12,\qquad h_0=(2a-\tfrac12)/3 .
\]
For the full set in (5) use (6), \(b\le2B\) and the first bound of (2).
Since \(BLy_0\ll d^\delta L^3\), \((BL)^{2/3}y_0^{1/3}\ll d^{h_0}L^{4/3}\) and \(\delta<h_0\), we obtain
\[
              \max_{\zeta\in\Omega}\log^+|c_\zeta|
                       \ll d^{h_0}L^4 .                              \tag{7}
\]

<a id="projection"></a>
## Projection after removing the prime part of the period

Suppose along a subsequence that some order has nonconstant weights.
For each such \(d\) choose the largest such order \(n\), put \(\Gamma=\Gamma_n\), \(w_j=c_{\zeta_n^j}\) for \(j\in\Gamma\), and set
\[
          H=\{u\in\Gamma\mid w_{uj}=w_j\text{ for all }j\in\Gamma\}.
\]
This is a proper subgroup and \(n\ge3\).
Galois compatibility gives \(w_u=w_1\) exactly for \(u\in H\), by applying every substitution \(\zeta_n\mapsto\zeta_n^j\) to the equality.

Fix any prime \(p\nmid n\).
Write \(T=p^e M\) with \(p\nmid M\), so \(n\mid M\), and for \(u\in\Gamma\) put
\[
 A_u=\frac1M\sum_{k=1}^M t_{p^e k}\zeta_n^{uk}
     =\sum_{\substack{\eta\in\Omega\\ \eta^{p^e}=\zeta_n^u}}c_\eta
     =w_{p^{-e}u}
        +\sum_{\substack{1\le i\le e\\np^i\in\mathcal N}}
                        \varphi(p^i)b_{np^i}.                         \tag{8}
\]
The middle equality follows by summing powers of an \(M\)-th root of unity.
The order of \(\eta^{p^e}\) is the part of the order of \(\eta\) prime to \(p\).
Thus the only contributions have orders \(np^i\) with \(0\le i\le e\).
Each contributing root is the product of \(\zeta_n^{p^{-e}u}\) and a primitive \(p^i\)-th root, with the exponent computed modulo \(n\).
For \(i>0\) maximality of \(n\) gives the common weight \(b_{np^i}\), so all these terms cancel in differences.

Write \(\mathcal O_n=\mathbb Z[\zeta_n]\).
Equation (8) gives \(M(w_j-w_l)\in\mathcal O_n\) for all \(j,l\in\Gamma\).
For \(p\le X\), (1) gives
\[
 M(A_u-A_{p^{-1}u})
   =\sum_{k=1}^M(t_{p^e k}-t_{p^{e+1}k})\zeta_n^{uk}
       \in p\mathcal O_n .
\]
Here \(k\mapsto pk\) permutes the classes modulo \(M\) and \(t_{p^e k}\) is periodic in \(k\) modulo \(M\).
Taking \(u=p^{e+1}j\) gives \(M(w_{pj}-w_j)\in p\mathcal O_n\).

The full period projection \(Tw_j=\sum_{k=1}^T t_k\zeta_n^{jk}\) also holds by geometric summation.
Taking the greatest common divisor of \(T\) and the integers \(T/p^{v_p(T)}\) for primes \(p\mid T\) with \(p\nmid n\) gives
\[
 D=\prod_{q\mid n,\ q\ {\rm prime}}q^{v_q(T)},\qquad
 \log D\ll L^2,\qquad D(w_j-w_l)\in\mathcal O_n .                    \tag{9}
\]
Here \(v_q\) denotes the prime exponent and the integrality follows by Bézout's identity.
Each prime power in \(D\) divides an order in \(\mathcal N\), hence has logarithm \(O(L)\) by (4), and there are \(O(L)\) distinct primes dividing \(n\).
For \(p\le X\) with \(p\nmid n\), multiply the divisibility with factor \(M\) by \(D\) and cancel \(M\) modulo \(p\) using (9).
This gives
\[
                 D(w_{pj}-w_j)\in p\mathcal O_n .                    \tag{10}
\]
Every element of \(\mathcal O_n\) maps to an algebraic integer under every embedding and to a \(p\)-adic integer under every embedding into \(\overline{\mathbb Q}_p\), since roots of unity are units.
In particular \(p\nmid D\) in (10), so the unscaled difference lies in \(p\overline{\mathbb Z}_p\) at every place over \(p\), where \(\overline{\mathbb Z}_p\) is the valuation ring in \(\overline{\mathbb Q}_p\).

<a id="index"></a>
## Bounding the index of the stabilizer

We use the following norm inequality in any cyclotomic field \(K\).
If \(0\ne\beta\) is an algebraic integer in \(K\) and \(\beta/p\) is integral for each prime in a finite set \(\mathcal P\), then
\[
       \sum_{p\in\mathcal P}\log p
          \le \frac1{[K:\mathbb Q]}
                 \sum_{\sigma:K\hookrightarrow\mathbb C}
                         \log^+|\sigma(\beta)| .                    \tag{11}
\]
Indeed the product of the conjugates is a nonzero rational integer, divisible by \(p^{[K:\mathbb Q]}\) for each such \(p\) by taking the norm of \(\beta/p\).

For each character \(\chi\) of \(\Gamma\) put \(S_\chi=\sum_{j\in\Gamma}w_j\chi(j)\).
The kernels of those \(\chi\) with \(S_\chi\ne0\) intersect in \(H\).
Indeed the translations on functions on \(\Gamma\) commute and have finite order, so successive diagonalization on their invariant eigenspaces gives a simultaneous eigenbasis.
Each eigenfunction is a scalar times a character by evaluation at the identity, and distinct characters are orthogonal since the sum of any nonprincipal character vanishes by translation.
Translation of \(w\) by \(u\) multiplies \(S_\chi\) by \(\chi(u)^{-1}\), proving the intersection formula.
Starting with \(\Gamma\), whenever the intersection still exceeds \(H\) choose a kernel that reduces it.
Each reduction at least halves the size, so \(O(L)\) nonprincipal characters suffice by (4).

For each chosen character,
\[
 \beta_\chi=D S_\chi
       =\sum_{j\in\Gamma}D(w_j-w_1)\chi(j)
       \in\mathbb Z[\zeta_{n\varphi(n)}]\setminus\{0\}
\]
by (9), since character values have orders dividing \(\varphi(n)\).
For \(p\le X\) with \(p\nmid n\varphi(n)\) and \(\chi(p)\ne1\), summing (10) with factors \(\chi(j)\) gives
\[
       (\chi(p)^{-1}-1)\beta_\chi\in p\mathbb Z[\zeta_{n\varphi(n)}].
\]
If \(\lambda=\chi(p)^{-1}\) has order \(r>1\), then \(r=\sum_{i=0}^{r-1}(1-\lambda^i)\) is a multiple of \(1-\lambda\) in this ring.
Since \(p\nmid r\), the factor is invertible modulo \(p\).
Thus \(\beta_\chi/p\) is integral at every embedding.
All conjugates of the weights at order \(n\) are among the same weights and every conjugate of a character value has modulus one.
By (7), (9) and (11) in \(\mathbb Q(\zeta_{n\varphi(n)})\), the sum of \(\log p\) for these primes is \(O(d^{h_0}L^4)\) per character.

Take \(Y=\min(X,d)\), so \(Y\gg d^{1-a}/L\) and \(\log Y\asymp L\).
Every prime coprime to \(n\) whose class lies outside \(H\) is detected by at least one of the chosen characters.
Counting also the \(O(L)\) prime divisors of \(n\varphi(n)\), we obtain
\[
       \#\{p\le Y\text{ prime}\mid p\bmod n\notin H\}
               \ll d^{h_0}L^5,\qquad h_0<(1-a)/2 .                  \tag{12}
\]
The strict inequality is equivalent to \(7a<4\).

We need only \(\pi(x)\gg x/\log x\) for large \(x\), where \(\pi(x)\) counts primes at most \(x\).
This follows also from [Ked07, Spring 2007, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and error exponent two.
For a direct proof take \(k=\lfloor x/2\rfloor\).
The central binomial coefficient is at least \(4^k/(2k+1)\), being the largest term in the binomial sum.
Its exponent at \(p\) is the sum over \(i\ge1\) of \(\lfloor 2k/p^i\rfloor-2\lfloor k/p^i\rfloor\), by counting multiples in the factorials.
Each summand is zero or one and vanishes for \(p^i>2k\), so each prime contributes at most \(\log x\) to its logarithm.
This proves the lower bound.

For \(n\le X\) we have \(n\le Y\) eventually by (4).
After (12) there are \(\gg Y/L\) primes up to \(Y\) with class in \(H\).
Each individual class contains at most \(1+Y/n\le2Y/n\) integers in this range, so \(|H|\gg n/L\).
For \(n>X\) we have \(\sqrt n\ll d^{a/2}L^{1/2}=o(Y)\) because \(a/2<1-a\).
Also \(\sqrt n\gg d^{(1-a)/2}/\sqrt L\), so the exception count in (12) is \(o(\sqrt n/L)\).
Thus \(\gg\sqrt n/L\) primes up to \(\sqrt n\) have class in \(H\).
Products of two distinct such primes from unordered pairs are distinct integers at most \(n\), hence give distinct classes in \(H\).
This gives \(|H|\gg n/L^2\), and in both cases
\[
                        I=[\Gamma:H]\ll L^2 .                       \tag{13}
\]

<a id="cosets"></a>
## Using the average size of the conjugates

For \(m\in\mathcal N\) put
\[
           W_m=\frac1{\varphi(m)}
              \sum_{j\in\Gamma_m}\log^+|c_{\zeta_m^j}|.
\]
For a coset \(uH\ne H\) in \(\Gamma\), the algebraic integer \(\beta=D(w_u-w_1)\) is nonzero.
Every prime \(p\le Y\) with class in \(uH\) satisfies \(w_p=w_u\), so (10) with \(j=1\) gives \(\beta/p\in\mathcal O_n\).
The conjugates of \(\beta\) indexed by \(j\in\Gamma\) are \(D(w_{uj}-w_j)\).
Using \(|x-y|\le2\max(1,|x|)\max(1,|y|)\) in (11) gives
\[
             \sum_{\substack{p\le Y\ {\rm prime}\\p\bmod n\in uH}}
                    \log p\le\log(2D)+2W_n .
\]
By (9) and (13), if \(W_n\ll L^4\), the set \(\mathcal P\) consisting of all prime divisors of \(n\) and all primes \(p\le Y\) with class outside \(H\) has size \(O(L^6)\).
We show that this is impossible for a proper \(H\).

For a coset \(V\) of \(H\) define the periodic function on integers
\[
     F_V(x)=\mathbf 1_V(x\bmod n)-I^{-1}\mathbf 1_\Gamma(x\bmod n).
\]
Its sum over a period is zero.
We first prove, uniformly for \(Z\ge0\), that
\[
        \left|\sum_{1\le x\le Z}F_V(x)\right|
                           \le \sqrt n\,d^{o(1)} .                   \tag{14}
\]
Put \(\widehat F(r)=\sum_{x\bmod n}F_V(x)\mathrm e(-rx/n)\).
By summing geometric series over \(r\bmod n\),
\[
 \sum_{r\bmod n}|\widehat F(r)|^2
       =n\sum_{x\bmod n}|F_V(x)|^2=n|H|(1-I^{-1})\le n^2/I .
\]
A nonzero frequency \(r\) of additive order \(m=n/\gcd(n,r)\) has at least \(\varphi(m)/I\) distinct translates \(hr\) with \(h\in H\).
Indeed \(\Gamma_n\to\Gamma_m\) is onto by lifting units at each prime power and combining the lifts by the Chinese remainder theorem.
The image of \(H\) has index at most \(I\) and acts freely on \(r\).
Since \(F_V(hx)=F_V(x)\), the transform is constant on these translates, giving \(|\widehat F(r)|\le n/\sqrt{\varphi(m)}\).

Write \(r/n=b/m\) in lowest terms with \(1\le b<m\).
The geometric sum of \(\mathrm e(rx/n)\) on the interval has modulus \(O(m/\min(b,m-b))\).
Fourier inversion, obtained by the same orthogonality with factor \(1/n\), bounds the left side of (14) by
\[
       O\left(\sum_{\substack{m\mid n\\m>1}}
                     \frac{m\log(2m)}{\sqrt{\varphi(m)}}\right)
         \ll \sqrt n\,L^{3/2}\tau(n),
\]
where \(\tau(n)\) counts positive divisors.
For each fixed \(\rho>0\), the factor \(k+1\) for \(p^k\) in \(\tau(n)\) is at most \(p^{\rho k}\) when \(p^\rho\ge2\).
For each of the finitely many smaller primes the ratio \((k+1)/p^{\rho k}\) is bounded in \(k\).
This gives \(\tau(n)\ll_\rho n^\rho\), proving (14) uniformly by (4).

<a id="sieve"></a>
## Integers avoiding the exceptional primes

Assume \(|\mathcal P|\ll L^6\) and let \(S\) be the positive integers at most \(Y\) divisible by no prime of \(\mathcal P\).
Every member represents an element of \(H\) by prime factorization.
Thus
\[
                  \sum_{x\in S}F_H(x)=(1-I^{-1})|S|.                 \tag{15}
\]
Truncate inclusion-exclusion at \(k=\lceil(\log L)^2\rceil\) primes.
If \(x\) has \(j\) distinct prime divisors in \(\mathcal P\), the pointwise error is at most \(\binom{j}{k+1}\).
Indeed it vanishes for \(j\le k\), and for \(j>k\) the alternating sum through \(k\) is \((-1)^k\binom{j-1}k\) by Pascal's identity.
Consequently for any weights of modulus at most one the error in the count is bounded by
\[
 Y\sum_{\substack{\mathcal D\subseteq\mathcal P\\|\mathcal D|=k+1}}
       \frac1{\prod_{p\in\mathcal D}p}
       \le Y\frac{\lambda^{k+1}}{(k+1)!},\qquad
       \lambda=\sum_{p\in\mathcal P}1/p\ll\log L .
\]
The bound on \(\lambda\) follows by comparing the \(i\)-th prime in the set with \(i+1\).
The last error is \(o(Y L^{-A})\) for every fixed \(A>0\), since \(\log(k!)\ge k\log k-k\) by integration.
The same bound holds for the absolute tail of the product expansion of \(Y\prod_{p\in\mathcal P}(1-1/p)\), by summing \(Y\lambda^j/j!\) for \(j>k\) with successive ratios tending uniformly to zero.

There are at most \((1+|\mathcal P|)^{k+1}=d^{o(1)}\) retained terms.
Replacing each count of multiples of \(b=\prod_{p\in\mathcal D}p\) by \(Y/b\) costs at most one per term, so
\[
 |S|=Y\prod_{p\in\mathcal P}(1-1/p)+O(d^{o(1)})+o(Y L^{-8})
             \gg Y L^{-6} .
\]
Here the product is at least \(1/(1+|\mathcal P|)\) by the same ordered comparison.
For the weighted sum in (15) the terms with \(\gcd(b,n)>1\) vanish.
For the others \(F_H(bx)=F_{b^{-1}H}(x)\), so (14) with \(Z=Y/b\) gives an absolute bound \(\sqrt n\,d^{o(1)}+o(Y L^{-8})\) after summation.
This is \(o(Y L^{-6})\) by (4) and \(a/2<1-a\), contradicting (15) since \(I\ge2\).
In particular \(W_n\ll L^4\) is impossible on any subsequence with the chosen largest nonconstant order.

<a id="average"></a>
## Averaging the second circle estimate over an order

Keep this \(n\) fixed for each \(d\) on the supposed subsequence.
Remove complete orders only from the analytic sum, retaining a set \(\mathcal A\) containing \(n\).
Suppose each removed weight has \(\log^+|c_\zeta|\ll L^4\) uniformly.
At both radii \(R\) in (2) we have \(R/(1-R)\le B\) eventually, since \(By_0\to\infty\).
Thus the removed sum has modulus at most \(2B^2\exp(O(L^4))\).
By (2) this gives \(f_{y_0}\ll L^4\) everywhere and \(f_{1/B}\ll L^4\) off \(E\) for the retained sum.
Suppose also that for some \(0\le h\le h_0\)
\[
           \max_{\zeta\in\Omega_{\mathcal A}}\log^+|c_\zeta|
                          \ll d^h L^4 .                              \tag{16}
\]
Initially take \(\mathcal A=\mathcal N\) and \(h=h_0\) by (7).
Direct summation of the fractions gives \(f_{1/B}\ll d^h L^4\) everywhere.

Fix \(m\in\mathcal A\) and average (5) over its primitive roots at \(y=1/B\).
For a second order \(l\in\mathcal A\), put \(q=\operatorname{lcm}(m,l)\) and \(g=\gcd(m,l)\).
On the two full grids the differences \(j/m-k/l\) modulo one cover the grid of denominator \(q\) exactly \(g\) times each.
Indeed the image of the difference homomorphism has order \(q\) since \(q/m,q/l\) are coprime, and its kernel has size \(ml/q=g\).
Omitting equality of roots and enlarging to all pairs with nonzero difference, the total distance sum for this pair of orders is at most
\[
  2yg\sum_{i=1}^{q-1}\frac1{|1-\mathrm e(i/q)|}
         \ll ygq\log(2q)\ll ymlL .
\]
This uses \(\log(1+x)\le x\) and the chord bound, including when \(l=m\).
After summing in \(l\) and dividing by \(\varphi(m)\) the result is \(O(L^3)\) by (4).
Also \(by\le2\).

The average Poisson kernel satisfies
\[
 \frac1{\varphi(m)}\sum_{j\in\Gamma_m}P_y(t-j/m)
 \le\frac m{\varphi(m)}P_{my}(mt)\ll L(1+B/m).
\]
Indeed the full grid average keeps just the frequencies divisible by \(m\) in the absolutely convergent expansion \(P_y(t)=\sum_{k\in\mathbb Z} e^{-|k|y}\mathrm e(kt)\) from geometric summation.
The resulting kernel is at most \(1+2/(e^{my}-1)\le1+2/(my)\).
The primitive average has integral one, so the part off \(E\) contributes \(O(L^4)\).
On \(E\) use the uniform kernel bound and (16).
We obtain
\[
 \begin{aligned}
 W_m&\ll L^4+d^h L^4\,\frac{BL}{d}\,L(1+B/m)\\
    &\ll L^4+L^6\left(d^{h+a-1}+d^{h+2\delta}/m\right).
 \end{aligned}                                                       \tag{17}
\]
In particular \(h+a-1<0\) by (12).
For every fixed \(\epsilon>0\), all retained orders \(m>d^{h+2\delta+\epsilon}\) have \(W_m\ll L^4\).

<a id="descent"></a>
## Descending through the orders

Choose \(\epsilon>0\) so small that
\[
              h_0+4\delta+2\epsilon<\tfrac12 .
\]
The available margin before \(2\epsilon\) is \((8-14a)/3>0\).
At any stage with (16), put \(s=h+2\delta+\epsilon\).
If \(n>d^s\) infinitely often, (17) would give \(W_n\ll L^4\) there, contradicting (15) and its estimates.
Consequently \(n\le d^s\) eventually.
Every retained order above \(d^s\) then has constant weights by maximality of \(n\), and (17) gives \(\log^+|c_\zeta|\ll L^4\) for each of its roots.
Remove all those orders.
The original period and original integer sequence in (8)–(10) remain unchanged throughout.

The remaining roots have separation at least \(d^{-2s}\) in turns and number \(b\le\sum_{l\le d^s}l\ll d^{2s}\).
Apply (5) at \(y_0\) with the arc count \(O(1+d^{2s}w)\) and the bound \(f_{y_0}\ll L^4\) after removal.
The term \(by_0\) is \(O(d^{2s-1/2}L^2)\), and the distance estimate following (6) is \(O(L+d^{2s-1/2}L^3)\).
Combining with (7) proves (16) anew with
\[
                  h(s)=\min\{h_0,\max(0,2s-\tfrac12)\}.             \tag{18}
\]
If \(s\le1/4\), this already gives \(W_n\ll L^4\).
Otherwise repeat the removal with \(s'=h(s)+2\delta+\epsilon\).
Starting at \(s_1=h_0+2\delta+\epsilon\), whenever \(1/4<s\le s_1\) we have
\[
            s-s'\ge\tfrac12-s-2\delta-\epsilon
                   \ge\tfrac12-h_0-4\delta-2\epsilon>0 .
\]
Thus a bounded number of steps depending only on the fixed exponents reaches \(s\le1/4\).
All constants from earlier removals remain uniform and only finitely many initial exceptions have been discarded.
This contradicts the impossibility of \(W_n\ll L^4\) and proves eventual constancy and rationality on every order.

<a id="integrality"></a>
## Möbius inversion and the integral prefix

Extend \(b_n\) by zero outside \(\mathcal N\).
Let \(\mu_{\rm M}\) be the Möbius function, zero on integers divisible by a prime square and \((-1)^{\omega(k)}\) on squarefree \(k\).
Define
\[
         e_m=\sum_{k\ge1}\mu_{\rm M}(k)b_{mk},\qquad
         \sum_{n\mid m}e_m=\sum_{r\ge1}b_{nr}\sum_{k\mid r}\mu_{\rm M}(k)=b_n .
\]
The inner divisor sum vanishes for \(r>1\) by expanding the product of \(1-1\) over its prime divisors and equals one at \(r=1\).
All sums have finite support by (4).
Since \(1-z^m=\prod_{\zeta^m=1}(1-z/\zeta)\), the negative logarithmic derivative multiplied by \(z\) of \(\prod_m(1-z^m)^{e_m}\) equals \(C\).
Here rational powers are defined by formal logarithm and exponential at constant term one, with each coefficient determined by finitely many terms.
The definition of \(U\) gives the same derivative and constant term, so the quotient has derivative zero and equals one in \(\mathbb Q[[z]]\).
This gives (3) with rational exponents.

By (4) every index in their support is \(O(BL)=o(d/L)\), hence at most \(J\) eventually.
For \(1\le m\le J\), assume inductively that all earlier exponents are integers.
Then \(U\prod_{l<m}(1-z^l)^{-e_l}\) has integer coefficients through degree \(J\), since inverses of integer series with constant term one have integer coefficients by recursion.
Its coefficient at degree \(m\) is \(-e_m\) by the remaining product.
Induction proves that all \(e_m\) and therefore all \(b_n\) are integers.

<a id="limits"></a>
## Scope of the implication

The two circle bounds and the congruences at all positive indices are hypotheses on the same sum of fractions at roots of unity.
The proof gives no transfer of these hypotheses to a part obtained by discarding other poles of a rational function.
The integer conclusion needs extra information even under (1) and (2).
For example take \(X=c\,d/(BL)\) and choose a prime \(X<q\le B\), possible since the prime count above gives \(\pi(B)\gg B/L\) and \(XL/B\to0\).
Then
\[
       C(z)=\frac{z^q}{1-z^q}=\frac1q\sum_{\zeta^q=1}\frac{z}{\zeta-z}
\]
has \(q\) roots in the sum and \(t_j=\mathbf 1_{q\mid j}\), so \(t_{pj}=t_j\) for \(p\le X\) prime.
For \(y\in\{y_0,1/B\}\) its modulus on the corresponding circle is at most \(1/(e^{qy}-1)\le B/q\) eventually, giving (2) with \(C_0=1\) and \(E\) empty.
All weights equal \(1/q\) and \([z^q]U=-1/q\).

The source links for the cyclotomic description and prime count identify the recorded statements, whose original proofs were outside the cited inspections.
Both facts used here were derived above.
No construction of such data for general shrinking records or resolution of the common contract follows here.

## Assessment history

### Decision rational-and-integral-weights

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:16 |
| status | proved |
| reason | I adopt (1)–(3) and the stated boundary example after R3003. I checked the projection after removing the prime part of the period, the role of the largest order with nonconstant weights, the cost of the exceptional primes on each coset, the use of the two analytic bounds on the same initial sum and the positive decrement in (18). The integer weights need the additional integral prefix. The proof leaves the supply of the hypotheses on a record to a separate argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v6](#statement) | Two circle controls and congruences give rational weights constant on each primitive order, with integer weights under an additional formal integrality condition. |
| argument | [Orders and periods](#orders) | Total degree, heights and possible orders. |
| argument | [Exterior comparison](#poisson) | Estimating one coefficient at a boundary pole. |
| argument | [First circle](#spacing) | Spacing and the first uniform height bound. |
| argument | [Prime part](#projection) | Merging the larger orders before comparing coefficients. |
| argument | [Stabilizer](#index) | Using the nonprincipal characters to bound the number of cosets. |
| argument | [Height over one order](#cosets) | Exceptional primes outside the stabilizer. |
| argument | [Character sum](#sieve) | Integers without exceptional prime divisors. |
| argument | [Second circle](#average) | Controlling average logarithmic sizes over a primitive order. |
| argument | [Decreasing thresholds](#descent) | Successive removal of larger orders with constant coefficients. |
| argument | [Integral prefix](#integrality) | Möbius inversion and integral Euler exponents. |
| argument | [Example](#limits) | Extra hypothesis needed to obtain integers. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Primitive conjugates and cyclotomic polynomial degrees. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime counts in fixed ratio intervals at modulus one. |
| support | [C1006 v4](Yin_C_G1006_v4.md#limits) | Motivation concerning weights of a late recurrence. |
| support | [C1006 v3](Yin_C_G1006_v3.md#primes) | Related prime congruences. |
| support | [C1004 v2](Yin_C_G1004_v2.md#classes) | Related formal Euler factorization. |
| review | [R3003](../audits/reviews/Yin_R_G3003_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-and-integral-weights)
