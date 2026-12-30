---
author: Yin
---

# Simultaneous congruences for the initial coefficients of a quotient by a cyclotomic product

<a id="origin"></a>
## Recovering an integral polynomial from several periods

On 30 December 2026 UTC I proposed this comparison as a strategy delegate for Sheng Yin and developed the argument in a subsequent proof assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The starting point is the [cost of agreement at zero in C993 v2, (3)](Yin_C_G0993_v2.md#statement), checked in [R2835](../audits/reviews/Yin_R_G2835_v1.md#finding).
The [periodic trace construction in C992 v1](Yin_C_G0992_v1.md#statement) uses a period of all power traces modulo one integer.
Here the data are the first coefficients of a quotient of the input polynomial.
Each prime can use its own period, and all primes must admit the same integral cyclotomic product in the denominator.

The upper bound keeps the signed carries of the actual coefficients after Chinese remaindering.
The coordinating researcher pointed out that an additive decomposition into periodic sequences need not give the prescribed period at each prime.
I separate those tests on a degree-ten input and examine the cost of eliminating the carries on a family of Salem polynomials.

<a id="statement"></a>
## An upper bound and its consequence on shrinking records

Use natural logarithms, probability arclength \(\nu\) on the unit circle and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) as in Den09, arXiv v1, §1, pp. 1–2.
For a nonzero polynomial \(F(z)=a\prod_i(z-\alpha_i)\) we have
\[
 m(F)=\log|a|+\sum_i\log\max(1,|\alpha_i|)
     =\int \log|F|\,d\nu .
\]
This counts multiplicities and includes roots on the circle by [Hay59, TIFR electronic edition, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).

Take \(P\in\mathbb Z[z]\) of degree \(d\) with \(P(0)=1\) and an integer \(1\le k<d\).
Set \(D=d-k-1\).
Write \(\Psi_1=1-z\) and \(\Psi_m=\Phi_m\) for \(m>1\), where \(\Phi_m\) is the cyclotomic polynomial of order \(m\).
Use [Bel17, 12 April 2017, pp. 3 and 6, Theorem 7](../audits/literature/Bel17/Yin_U001.md#bel17-u001) for integrality, degree \(\varphi(m)\) and the factorization of \(1-z^m\) with this normalization.
For any finitely supported nonnegative integers \(e_m\) take
\[
 A=\prod_{m\ge1}\Psi_m^{e_m},\qquad \sum_m\varphi(m)e_m\le D,\qquad
 b_j=[z^j]\big(P/A\big),\quad T=\sum_{j=0}^k b_jz^j,\quad Q=AT.                \tag{1}
\]
The quotient is a formal series at zero.
We allow \(A=1\).

Take a finite nonempty set \(\mathcal P\) of distinct primes and \(M=\prod_{p\in\mathcal P}p\).
For each \(p\) choose a positive integer \(q_p\), a function \(f_p\) from \(\mathbb Z/q_p\mathbb Z\) to \(\mathbb F_p\) with \(f_p(0)=1\), and a default value \(\lambda_p\in\mathbb F_p\).
Let \(h_p\) count the residue classes where \(f_p\) differs from \(\lambda_p\).
Require the simultaneous congruences
\[
             b_j\equiv f_p(j\bmod q_p)\pmod p
        \qquad(0\le j\le k,\ p\in\mathcal P).                         \tag{2}
\]
The periods can share arbitrary factors and may be divisible by the primes.
Only the indices from zero through \(k\) enter the congruences.

For an integer \(x\), let \([x]_M\) be its unique representative in \([-M/2,M/2)\).
Put
\[
 r_j=[b_j]_M,\qquad c_j=(b_j-r_j)/M,\qquad
 C(z)=\sum_{j=0}^k c_j z^j,\qquad
 \|c\|_2=\left(\sum_{j=0}^k c_j^2\right)^{1/2},\qquad
 L=\prod_{p\in\mathcal P}(1+2h_p).
\]
In each coordinate \(p\), label an index \(j\) by its exceptional residue class if it has one and by a common default symbol otherwise.
Group the indices by their full tuple of labels.
In increasing order within each group count the changes in \(c_j\) between successive members and let \(J\) be the sum of those counts.
Write
\[
 B=\max_{0\le j\le k}|b_j|,\qquad
 K=\sqrt{2}\int |1-z|^{-1/2}\,d\nu(z).
\]

**Coefficient estimate.**
The polynomial \(Q\) is integral, has constant term one and degree at most \(d-1\), and agrees with \(P\) through degree \(k\).
Its [absolute logarithmic Mahler height](Yin_C_G0993_v2.md#statement) satisfies
\[
 \boxed{\quad
 e^{\mathfrak m(Q)/2}= e^{m(T)/2}
 \le \min\left\{
       K\sqrt{M/2}\,L+\sqrt M\,\|c\|_2^{1/2},
       \ K\sqrt B\,L(1+J)
        \right\} .\quad}                                               \tag{3}
\]
The [test for a common product](#digits) is exact for fixed data in (2).
For these data the [number of possible signed carry vectors](#count) is at most \(\exp(O(\sqrt{D/M}))\).
It includes a [degree obstruction at high indices](#high) and a version using the actual bound \(B<M/2\).
For the [Salem family below](#salem), the profiles at three and five admit a common product of degree five but [imposing this coefficient bound](#degree) costs degree exponential in the length of the interval.

**Application to the unrestricted problem.**
Take monic irreducible reciprocal integer inputs with \(P(0)=1\), \(0<\mu=m(P)\to0\) and every positive power of a root of degree \(d\).
For the Gram determinant \(D_{2d}(P)\) of the coefficient columns of \(z^jP\), \(0\le j<d\), in length \(2d\), put
\[
                  G=d^{-1}\log D_{2d}(P)-2\mu .
\]
For \(k\ge\eta d\) with fixed \(0<\eta<1\), the two bounds
\[
 \begin{aligned}
  \log M+2\log L+\log(1+\|c\|_2)&\gg_\eta G,\\
  \log B+2\log L+2\log(1+J)&\gg_\eta G
 \end{aligned}                                                         \tag{4}
\]
hold uniformly on sufficiently late inputs.
In particular, if \(\log(BL)=o(G)\), some \(a_\eta>0\) gives \(J\ge \exp(a_\eta G)\) eventually.
This last conclusion allows arbitrarily large \(M\).

A [strict record in C933 v35, (9)](Yin_C_G0933_v35.md#records) attains the least positive logarithmic measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
That reduction supplies a sequence of strict records with the stated hypotheses on a tail if the unrestricted gap fails.
It would therefore suffice to construct choices making either left side of (4) \(o(G)\) on a subsequence of every shrinking sequence of strict records.

<a id="estimate"></a>
## The cost of the signed carries

The unit constant of \(A\) gives \(b_j\in\mathbb Z\) by successive division, and \(A(P/A-T)\) vanishes through order \(k\).
The degree bound follows from (1).
Every finite Gauss norm of \(Q\) equals one because \(Q\) is integral with constant one.
Its coefficients are rational and \(m(A)=0\), so \(\mathfrak m(Q)=m(Q)=m(T)\).

Each label tuple fixes the residues of \(b_j\) at all the primes.
They fix \(r_j\) by the [Chinese remainder theorem for integers, Hun74, III.2.25, p. 131](../audits/reviews/Yin_R_G1833_v1.md#finding).
In fact two lifts of this tuple differ by a multiple of each prime and hence of \(M\).
The indicator of a default label is one minus the sum of the \(h_p\) exceptional indicators, and an exceptional label has one indicator.
Multiplying across coordinates and summing over all tuples gives at most \(L\) terms before combining equal terms, since the total number of choices at \(p\) is \(1+h_p+h_p\).
Any intersection of the chosen residue classes is empty or a single progression.
Indeed, given one member, all other members differ from it by multiples of the least common multiple of the corresponding periods, and every such translate is a member.
An empty list of restrictions gives step one.

On an interval, the generating polynomial of a nonempty progression has the form
\(z^u(1-z^{qv})/(1-z^q)\) with \(u\ge0\), \(q,v\ge1\).
Its integral of the square root of the modulus is at most \(K\) by \(|1-z^{qv}|\le2\) and invariance of probability arclength under powering.
The singularity of \(|1-z|^{-1/2}\) at one is integrable.
By subadditivity of the square root and the bound \(|r_j|\le M/2\), the contribution of \(\sum r_jz^j\) is at most \(K\sqrt{M/2}\,L\).
The identity \(T=\sum r_jz^j+MC\) keeps the signs of all carries.
Orthogonality of the powers of \(z\) and the probability normalization give
\[
 e^{m(T)/2}\le\int |T|^{1/2}\,d\nu,\qquad
 \int |C|^{1/2}\,d\nu\le \left(\int|C|^2\,d\nu\right)^{1/4}
                       =\|c\|_2^{1/2}.
\]
The first inequality is the arithmetic and geometric mean inequality.
These estimates give the first bound of (3).

Within a group the centered value is constant.
Partition the ordered members into runs on which the carry is constant.
Each run is the intersection of its group with the interval from its first to its last member.
On this intersection the actual coefficient is constant with modulus at most \(B\).
The first runs together use at most \(L\) progression terms over all groups.
Each additional run uses at most \(L\) terms by the same expansion restricted to its interval.
This gives the second bound of (3).

We have \(Q\ne P\) by degree, so [C993 v2, (3)](Yin_C_G0993_v2.md#statement) gives
\[
 k+1\le\operatorname{ord}_0(P-Q)\ll d(1+\mathfrak m(Q))/G .
\]
By [C933 v186, (1)](Yin_C_G0933_v186.md#statement), \(\mu^{-1/3}\ll G\ll\log(2d)\).
Thus \(G\to\infty\), and taking logarithms in (3) and absorbing absolute additive constants proves (4).
For any choice of one predicted carry per group, every change has an incorrect prediction at one of its two ends.
Each index is used at most twice, so at least \(J/2\) indices disagree with the predictions.

<a id="digits"></a>
## Which prime conditions come from one cyclotomic product?

For \(F(z)=\prod_i(1-\gamma_i z)\) put \(F_{[p]}(z)=\prod_i(1-\gamma_i^p z)\), keeping multiplicities.
By [C911 v1, (3)](Yin_C_G0911_v1.md#digits) applied at \(a=1\) to \(z^{\deg F}F(1/z)\) and reversed back, \(F_{[p]}\in\mathbb Z[z]\) and \(F_{[p]}\equiv F\bmod p\) for integral \(F\) of constant term one.
For the reciprocal inputs of (4), power-degree preservation makes \(P_{[p]}\) the minimal polynomial of the powered root, with \(m(P_{[p]})=p\mu\) by the root formula.
For a root of unity of order \(m\) the new order is \(m/\gcd(m,p)\).

Write \(R_p(z)=\sum_{j=0}^{q_p-1}f_p(j)z^j\) in \(\mathbb F_p[z]\).
In \(\mathbb F_p[z]/(z^{k+1})\), condition (2) is equivalent to
\[
  (1-z^{q_p})\overline{P_{[p]}}=R_p\,\overline{A_{[p]}},
  \qquad
  \bar A=F_p:=\frac{(1-z^{q_p})\bar P}{R_p}.                         \tag{5}
\]
Indeed \(R_p/(1-z^{q_p})\) has the prescribed repeating coefficients, and all divided series have constant term one.
Thus powering preserves the coefficient conditions at \(p\) even when some cyclotomic orders change.

Let \(\mu_{\rm Mob}\) denote the Möbius function.
For a proposed list of multiplicities in (1), put
\[
              u_j=\sum_{m:\,j\mid m}\mu_{\rm Mob}(m/j)e_m
                 \qquad(1\le j\le k).
\]
The [cyclotomic expansion in C345 v148](Yin_C_G0345_v148.md#lower) gives
\(A\equiv\prod_{j=1}^k(1-z^j)^{u_j}\bmod z^{k+1}\) over the integers.
For each \(p\) determine the unique digits \(0\le a_{p,j}<p\) with
\[
              F_p=\prod_{j=1}^k(1-z^j)^{a_{p,j}}
                        \quad\text{in }\mathbb F_p[z]/(z^{k+1}).
\]
At step \(j\) take the negative of the coefficient at \(j\) after dividing by the preceding factors, represented in \([0,p-1]\).
Indeed the coefficient of the new factor at \(j\) is \(-a_{p,j}\), and multiplying by it preserves all earlier coefficients.

For every \(1\le i\le k\) prime to \(p\), let \(s\) be the largest integer with \(ip^s\le k\).
Impose the nonnegativity and degree restrictions of (1).
Then (2) holds if and only if
\[
 \boxed{\quad
       \sum_{a=0}^s p^a u_{ip^a}
       \equiv \sum_{a=0}^s p^a a_{p,ip^a}\pmod{p^{s+1}}
       \quad(p\in\mathcal P,\ p\nmid i).\quad}                        \tag{6}
\]
In characteristic \(p\), the factors on this chain combine into \(1-z^i\) raised to the exponent on the left.
Its \(p^{s+1}\)-st power is one in the truncated ring, and its \(p^s\)-th power has a nonzero coefficient at \(ip^s\).
Reducing the exponent modulo \(p^{s+1}\) and expanding it in base \(p\) therefore gives the digits for that chain, also for signed \(u_j\).
The chains partition the indices.
Uniqueness of the full digit expansion proves necessity as well as sufficiency.
This is a finite system in the same \(e_m\) for every \(p\), since \(\varphi(m)^2\ge m/2\) gives \(m\le 2D^2\) for every occupied order.
For the inequality, each prime power \(\ell^a\) exactly dividing \(m\) contributes \(\ell^{a-2}(\ell-1)^2\) to \(\varphi(m)^2/m\), at least one except for the factor \(1/2\) at \(2^1\).

<a id="high"></a>
## The last half of the interval and a bound on the actual coefficients

Let \(I=\{i\in\mathbb Z:k/2<i\le k\}\) and
\[
 \rho_D=\max\big(\{1\}\cup\{m/\varphi(m):\varphi(m)\le D\}\big).
\]
For \(i\in I\) let \(w_i\) be the least absolute value of an integer congruent to \(a_{p,i}\) modulo every \(p\in\mathcal P\) with \(p\nmid i\).
Use \(w_i=0\) for an empty list.
Since \(ip>k\), (6) requires \(|u_i|\ge w_i\).
Every solution satisfies
\[
 \boxed{\qquad
 \sum_{i\in I}w_i\le \frac{2D\rho_D}{k},\qquad
 \sum_{i\in S}\varphi(i)w_i\le D
 \quad\text{if }S\subseteq I,\ \
 \varphi(\operatorname{lcm}(i,j))>D\ \text{for distinct }i,j\in S .
 \qquad}                                                              \tag{7}
\]
Indeed each \(m\) has at most \(2m/k\) divisors in \(I\), by counting the complementary divisors \(m/i\).
Summing their contributions gives the first inequality.
For the second, \(\varphi(i)\le\varphi(m)\) for \(i\mid m\) by the prime factorization.
Thus each occupied \(m\) is divisible by at most one member of \(S\), and its contribution to the second sum is at most \(\varphi(m)e_m\).
For \(k=\lfloor d/4\rfloor\) and large \(d\) one may take all primes of \(I\) together in the second bound, since the totient of a product of two such primes exceeds \(D\).
In particular their total \(w_i\) is at most six eventually, by integrality and \(D/(k/2-1)\to6\).

Suppose now that \(B<M/2\) is required.
First construct the centered \(r_j\) from the prescribed functions alone, and reject if any \(|r_j|\ge M/2\).
Then \(r_0=1\), and every eligible product must realize \(b_j=r_j\) at every index.
Compute the unique integers \(u_j^*\) from
\[
 \frac{P}{\sum_{j=0}^k r_jz^j}
       \equiv \prod_{j=1}^k (1-z^j)^{u_j^*}\pmod{z^{k+1}}.           \tag{8}
\]
Successive division now works over \(\mathbb Z\), since the coefficient at \(j\) of the \(j\)-th factor is \(-u_j^*\).
For this requirement replace (6) by \(u_j=u_j^*\) for every \(j\).
These equalities are sufficient by division in (8) and necessary by uniqueness.
Both estimates in (7) hold with \(|u_i^*|\) in place of \(w_i\).
For any smaller prescribed bound one also checks it on the \(r_j\).

<a id="count"></a>
## How many signed carry vectors can the same profiles admit?

Keep \(P,k\) and all the functions in (2) fixed.
As \(A\) varies subject to (1)–(2), the number \(N\) of distinct vectors \((c_0,\ldots,c_k)\) satisfies
\[
                        N\le\exp\big(O(\sqrt{D/M})\big).              \tag{8a}
\]
The implied constant is absolute and there is no restriction on the multiplicities of \(A\).
Here different vectors mean different lists of actual quotient coefficients, since the centered values are fixed.
The [coefficient classes of C345 v1021](Yin_C_G0345_v1021.md#statement) prescribe the whole reduction and impose squarefreeness.
We use the separation of possible exponents with the preceding coefficients fixed.

Given \(b_0,\ldots,b_{j-1}\), the earlier \(u_i\) are determined by division as in (8) with these actual coefficients.
Since \((1-z^j)^{-u_j}\equiv1+u_jz^j\bmod z^{j+1}\), we have
\[
              b_j=u_j+[z^j]\,P\prod_{i<j}(1-z^i)^{-u_i}.
\]
Thus (2) determines \(u_j\bmod M\) at this step.
Also \(\varphi(j)|u_j|\le D\) by summing the costs of all occupied multiples of \(j\).
Consequently two choices at \(j\) with identical earlier coefficients require \(\varphi(j)\le2D/M\).
To count them together, encode each step by the signed integer \(y_j=(u_j-[u_j]_M)/M\).
The encoding is injective on the lists since the preceding steps determine the centered representative needed at the next step.

Put \(\omega(j)=\varphi(j)^2/j\).
Then
\[
 \sum_{j\le k} \omega(j)|y_j|
 \le\frac{2}{M}\sum_{j\le k} \omega(j)|u_j|
 \le\frac{2}{M}\sum_m e_m\sum_{j\mid m}|\mu_{\rm Mob}(m/j)|\omega(j)
 \ll D/M .                                                            \tag{8b}
\]
For the last bound divide the inner sum by \(\varphi(m)\) and factor over the prime powers \(p^a\) exactly dividing \(m\).
The local ratio \((\omega(p^a)+\omega(p^{a-1}))/\varphi(p^a)\) is \(1+1/(p(p-1))\) for \(a=1\) and \(1-1/p^2\) otherwise.
The product is bounded since \(\sum_{n\ge2}1/(n(n-1))\) converges.

The number of \(j\ge1\) with \(\omega(j)\le X\) is \(O(X)\) for every \(X>0\).
Use the [totient counting argument of C345 v148](Yin_C_G0345_v148.md#lower) with fourth powers.
For \(a_p=(1-1/p)^{-4}-1=O(1/p)\), expansion over squarefree divisors gives
\[
 \sum_{j\le Y}(j/\varphi(j))^4
      \le Y\prod_p(1+a_p/p)\ll Y .
\]
On \(2^lX<j\le2^{l+1}X\) with \(l\ge0\), the condition \(\omega(j)\le X\) implies \((j/\varphi(j))^4>2^{2l}\).
Thus these intervals contribute \(O(2^{-l}X)\) each, and \(j\le X\) contributes at most \(X\).
Upon sorting the first \(k\) weights in increasing order, the \(i\)-th is at least a constant times \(i\).
Writing \(\pi\) for the sorting permutation, (8b) gives \(\sum_i i|y_{\pi(i)}|\ll D/M\).
The [signed integer vector bound of C345 v685](Yin_C_G0345_v685.md#count) now gives (8a), including the singleton bound when \(D=0\).

For a lower construction write \(r=|\mathcal P|\) and choose an integer \(1\le s\le k\) with \(2^{r-1}M s(s+1)/2\le D\).
For each \(1\le j\le s\) choose either of the two products
\[
              U_j^\pm=\prod_{\substack{t\mid M\\\mu_{\rm Mob}(t)=\pm1}}
                              (1-z^{jt})^{M/t}.
\]
Each has degree \(2^{r-1}Mj\).
At any \(p\mid M\), pairing \(t\mid M/p\) with \(pt\) gives opposite signs of the Möbius function and equal reduced factors by Frobenius.
Hence the products of the chosen \(U_j^\pm\) agree modulo every such \(p\).
At the first different choice \(j\) their coefficients at \(j\) differ by \(M\) in absolute value, and their coefficients at all earlier indices agree.
Division of \(P\) by the two products preserves that absolute difference because all constant terms are one.
Thus \(2^s\) distinct carry vectors occur for a single set of profiles, taking \(q_p=k+1\) and using the common reductions of the quotient coefficients.
For bounded \(r\), \(k=\lfloor d/4\rfloor\) and \(D/M\to\infty\), one can take \(s\gg_r\sqrt{D/M}\).
This shows the order in (8a) is attained for unrestricted profiles.
These periods require no repeated positions, and the construction gives no small bound for \(L\) or the carry costs in (3).

<a id="example"></a>
## Two periods over the integers and periods at two primes

Use the [degree-ten example of C926 v27](Yin_C_G0926_v27.md#lehmer), checked in [R1807](../audits/reviews/Yin_R_G1807_v1.md#finding),
\[
         P_L=1+z-z^3-z^4-z^5-z^6-z^7+z^9+z^{10}.
\]
It is monic, irreducible and reciprocal, with one exterior root and full degree at every positive power.
Take \(k=6\), \(D=3\) and \(\mathcal P=\{2,3\}\).

For \(A=(1+z)^2\), multiplication by \(A\) verifies the list
\[
 (b_0,\ldots,b_6)=(1,-1,1,-2,2,-3,3),\qquad
 b_j=(2,-2)_{j\bmod2}+(-1,1,-1,0,0)_{j\bmod5},
\]
where tuple indices start at zero.
Period two modulo two fails at indices \(1,3\), and period five modulo three fails at \(0,5\).
For the opposite assignment, period five modulo two holds, and period two modulo three fails at \(1,3\).
In fact the list \((1,2,1,1,2,0,0)\) modulo three has no period below seven.
For shifts \(1,2,3,4,5,6\) respectively one can start the failed comparison at \(0,1,2,0,0,0\).
One can use \(q_2=5\) and \(q_3=7\) in (2), with no repetition required at three.
Here \(B=M/2\), and the last two entries have identical residues at both primes.
Centering in \([-3,3)\) gives \(c_5=0\) and \(c_6=1\).

For the same \(P_L\) and primes take \(A=(1-z)(1+z)^2\).
Direct multiplication gives
\[
 (b_0,\ldots,b_6)=(1,0,1,-1,1,-2,1),\qquad
 Q=1+z-z^3-z^4-z^5-z^6+2z^7+z^8-z^9 .
\]
Here (2) holds with
\[
 q_2=4,\quad f_2=(1,0,1,1),\qquad
 q_3=6,\quad f_3=(1,0,1,2,1,1).
\]
Both periods repeat within the interval and share the factor two.
The default value one gives \(h_2=1,\ h_3=2\), and \(B=2<3\) gives zero carries.
This is a finite example of (1)–(3).
It supplies no sequence with \(\mu\to0\).

<a id="rigidity"></a>
## When two reductions determine the whole initial interval

The [largest differing index argument of C345 v1021](Yin_C_G0345_v1021.md#cyclotomic) gives injectivity at an odd prime for squarefree cyclotomic products.
Here a second prime allows an arbitrary multiplicity on one side of the comparison.
Consider complete reductions of two normalized cyclotomic products \(A\) and \(V\).
Suppose they agree modulo distinct primes \(p,\ell\), and every multiplicity in \(V\) is strictly less than \(p-1\).
Then \(A=V\).

To see this, write \(x_m=e_m(A)-e_m(V)\) for the differences of their cyclotomic multiplicities.
By the [reduction formula in C938 v2](Yin_C_G0938_v2.md#cyclotomic), for \(p\nmid t\) the reduction of \(\Psi_{tp^a}\) is \(\bar\Psi_t^{\varphi(p^a)}\) in characteristic \(p\).
Normalization at zero removes any scalar.
Distinct orders prime to \(p\) give disjoint simple root sets, so
\[
             \sum_{a\ge0}\varphi(p^a)x_{tp^a}=0\qquad (p\nmid t),     \tag{9}
\]
and the same equality holds with \(\ell\) in place of \(p\).
Suppose some difference is nonzero and choose the largest \(a\) such that \(x_{tp^a}\ne0\) for some \(t\) prime to \(p\).
Equation (9) excludes \(a=0\).
At that level a positive difference contributes at least \((p-1)p^{a-1}\), whereas all negative contributions from the lower levels together have magnitude at most
\[
              (p-2)\sum_{j=0}^{a-1}\varphi(p^j)=(p-2)p^{a-1}.
\]
Thus every difference at the highest level is nonpositive.
For an order \(m\) on this level write \(m=u\ell^b\) with \(\ell\nmid u\).
In the equation \(\sum_{j\ge0}\varphi(\ell^j)x_{u\ell^j}=0\) every order \(u\ell^j\) has the same exponent of \(p\) as \(m\).
Since the weights are positive, each such difference vanishes, a contradiction.

For \(p>\ell\) the endpoint \(p-1\) already allows different products with equal reductions at both primes.
Indeed (9) at both primes gives the same reduced multiplicities for
\[
           \Psi_1^{(p-1)(\ell-1)}\Psi_{p\ell}
            \quad\text{and}\quad
           \Psi_p^{\ell-1}\Psi_\ell^{p-1}.
\]
The two products have constant term one, which fixes the scalar in each reduction.

Now let \(A_0\) be a normalized cyclotomic product of degree \(s\) with largest multiplicity \(H\), using \(H=0\) for the empty product.
Suppose
\[
       k\ge2s,\qquad D\le2k+1,\qquad H+1<p-1 .                        \tag{10}
\]
If \(A\) in (1) gives the same quotient coefficients as \(A_0\) modulo both \(p\) and \(\ell\) through degree \(k\), then
\[
       A=A_0\qquad\text{or}\qquad
       A=A_0(1+\varepsilon z^t),\quad t>k,\quad \varepsilon\in\{1,-1\}.
                                                                         \tag{11}
\]
In particular the quotient coefficients agree over the integers throughout the interval, since the extra factor in (11) has constant term one and no further term through degree \(k\).

Indeed \(P(0)=1\) lets us cancel \(P\) and invert both series, so \(A\) agrees with \(A_0\) through degree \(k\) at both primes.
Write \(a=\deg A\).
For \(a\le k\) the complete reductions agree and the first assertion applies.
For \(a>k\) write \(t=a-s>s\).
Every normalized cyclotomic product \(U\) satisfies \(z^{\deg U}U(1/z)=\operatorname{lc}(U)U(z)\) by inversion of its roots and \(\operatorname{lc}(U)\in\{1,-1\}\).
Thus the coefficient of \(A\) at \(t\) is nonzero at either prime by reflection of the coefficient at \(s\).
If \(t\le k\) this contradicts agreement with \(A_0\).
For \(t>k\) set \(\varepsilon=\operatorname{lc}(A)/\operatorname{lc}(A_0)\).
The product \(V=A_0(1+\varepsilon z^t)\) has the same degree, leading coefficient and reductions through degree \(k\) as \(A\).
Reflection gives agreement also from \(a-k\) to \(a\), covering every index by (10).
The extra binomial has simple torsion roots, so the largest multiplicity of \(V\) is at most \(H+1\).
Applying (9) and the conclusion following it proves (11).

<a id="salem"></a>
## Forced positive and negative carries at overlapping orders

Take the [Salem polynomials of C345 v286, (1)](Yin_C_G0345_v286.md#statement), including the [irreducibility and signature argument](Yin_C_G0345_v286.md#salem) checked in [R562 v286](../audits/reviews/Yin_R_G0562_v286.md#salem-prescribed-finite-tests).
For \(h\ge1\) and \(d=60h\) they are
\[
 P_h(z)=1+z^2(z^3-z-1)\sum_{j=0}^{12h-1}z^{5j}
      \equiv \frac{1-z^2-z^3}{1-z^5}\pmod{z^d}.
\]
They are monic irreducible reciprocal polynomials whose roots are algebraic units, with a unique exterior root \(\beta_h>1\).
Every embedding of \(\mathbb Q(\beta_h)\) fixing \(\beta_h^a\), \(a\ge1\), sends \(\beta_h\) to a root of modulus \(\beta_h\), hence fixes it.
Separability gives \(\mathbb Q(\beta_h)=\mathbb Q(\beta_h^a)\).
Their measures tend to \(\log\theta>0\), where \(\theta^3-\theta-1=0\) and \(\theta>1\).

Put \(A_0=1-z^5\), \(\mathcal P=\{3,5\}\), \(M=15\) and \((v_0,\ldots,v_4)=(1,0,-1,-1,0)\).
Prescribe the reductions of
\[
   b^0_{5j+i}=(j+1)v_i \qquad(j\ge0,\ 0\le i<5)                      \tag{12}
\]
with \(q_3=15,\ q_5=25\).
The default zero gives \(h_p=3(p-1)\).
These are the coefficients of \(P_h/A_0\) through degree \(d-1\) by the displayed congruence and the expansion of \((1-z^5)^{-2}\).
Thus the simultaneous test (6) has a solution of degree five whenever \(D\ge5\).

Take \(k=20h\), so \(D=40h-1\).
Condition (10) holds with \(p=5,\ \ell=3,\ s=5,\ H=1\).
Every solution of (1)–(2) for the prescribed data has the entire integer list (12) through \(k\) by (11).
In particular, writing \(g(n)=\lfloor(n+7)/15\rfloor\) for \(n\ge1\), we have
\[
 \begin{aligned}
 B&=4h+1,\qquad c_{5j+i}=v_i g(j+1)\quad(5j+i\le k),\\
 \|c\|_2^2
   &=3\sum_{n=1}^{4h}g(n)^2+g(4h+1)^2
     =\frac{(4h)^3}{225}+O(h^2),\qquad J\ge\lfloor k/75\rfloor .
 \end{aligned}                                                         \tag{13}
\]
The carry formula uses symmetry of the centered interval on integers for odd modulus.
The sum follows from \(g(n)=n/15+O(1)\).
The exceptional labels at index zero recur together exactly at multiples of \(75\), where the carry increases by one at every visit.

For \(h\ge2\) both signs occur, for instance at indices \(35\) and \(37\).
In fact every one of these choices gives
\[
                      \mathfrak m(Q)=\log(4h+1)+O(1).                \tag{14}
\]
The coefficient of \(T\) at its top index \(20h\) is \(4h+1\), giving the lower bound by the root formula.
Multiplying \(T\) by \((1-z^5)^2\) gives \(1-z^2-z^3\) through degree \(k\), followed by at most ten coefficients of magnitude at most \(4B\).
Its circle supremum is at most \(3+40B\), and multiplication has preserved the measure.
This proves (14).
The estimate illustrates the cost of the carries even for a fixed number of exceptional classes.

<a id="degree"></a>
## Exponential degree under the centered coefficient bound

The same profiles give a test at every cutoff, including \(k=\lfloor d/4\rfloor\) where (10) can fail.
For \(1\le n<d\), let \(D_*(n)\) be the least degree of a normalized cyclotomic product giving (12) modulo three and five through \(n\), with all the actual quotient coefficients through \(n\) of magnitude at most seven.
In this minimum we allow degrees greater than \(d\).
There is a fixed \(\lambda>1\) such that, uniformly for large \(n<60h\),
\[
                  D_*(n)\asymp \lambda^n,\qquad
       \max_{n/2<i\le n} i|u_i^*|\gg \lambda^n .                       \tag{15}
\]
Here (8) uses \(P_h\) and cutoff \(n\).
In particular, for any product of degree at most \(D\) realizing the modular data through \(k\), every initial interval \(0,\ldots,n\) with \(n\le k\) on which all carries vanish satisfies
\[
                      n\le\frac{\log(1+D)}{\log\lambda}+O(1).          \tag{16}
\]
The product \(A_0\) passes the modular test throughout the interval, even where the centered bound requires exponential degree.

To prove this, put \(t=z^5\) and \(S(t)=\sum_{j\ge0}[j+1]_{15}t^j\).
The centered lift through \(n\) is the truncation of \((1-z^2-z^3)S(t)\).
Successive centered values increase by one with a subtraction of fifteen at \(j\equiv7\bmod15\).
Hence
\[
 (1-t)S(t)=\frac{1}{1-t}-\frac{15t^7}{1-t^{15}},\qquad
 H(t)=1+t+\cdots+t^{14}-15t^7.
\]
The required series on the left of (8) is therefore the truncation of
\[
                           W(z)=\frac{1-z^{75}}{H(z^5)} .             \tag{17}
\]
Thus the same rational function determines the required Euler exponents at every available cutoff.

On \(|t|=1\), equality in the triangle inequality for \(1+t+\cdots+t^{14}\) is necessary for \(H(t)=0\), forcing \(t=1\).
This root is double since \(t^{-7}H(t)=\sum_{a=-7}^7 t^a-15\) has first derivative zero and strictly positive second derivative at one.
Reciprocity and degree fourteen now give a root strictly inside the circle.
Write \(H(z^5)=\prod_{\beta}(1-\beta z)^{m_\beta}\) using distinct nonzero bases \(\beta\).
Set \(\lambda=\max_\beta|\beta|>1\).
For \(j\ge1\) the coefficients of the logarithmic derivative satisfy
\[
 x_j=-[z^j]\frac{zW'(z)}{W(z)}
     =75\,\mathbf 1_{75\mid j}-\sum_\beta m_\beta\beta^j,\qquad
 j u_j^*=\sum_{a\mid j}\mu_{\rm Mob}(j/a)x_a .                         \tag{18}
\]
The latter equality follows by expanding the logarithmic derivatives of the factors in (8) through degree \(j\) and inverting \(x_j=\sum_{a\mid j}a u_a^*\).

Let \(s_0\) be the number of distinct bases.
The vector of the sums in (18) for \(n-s_0+1\le j\le n\) is the matrix \((\beta^i)_{0\le i<s_0,\,\beta}\) applied to \((m_\beta\beta^{n-s_0+1})_\beta\).
The matrix is fixed and invertible since a polynomial of degree less than \(s_0\) vanishing on all its bases is zero.
Its inverse has bounded norm, so at least one such \(j\) gives \(|x_j|\gg\lambda^n\) for large \(n\).
The proper divisors in (18) contribute at most \(O(\sum_{a\le j/2}\lambda^a)=O(\lambda^{j/2})\).
This proves the high-index estimate in (15).
Also \(j|u_j^*|\ll\lambda^j\) for every \(j\).
Any eligible product agrees with \(W\) through \(n\), so its logarithmic derivative gives the same \(x_j\).
Each linear factor contributes a complex number of modulus one to \(x_j\), giving \(D_*(n)\ge |x_j|\) at the selected \(j\).

For the matching upper bound use the [construction of C345 v138](Yin_C_G0345_v138.md#packets) with the signed exponents of (18).
If \(u_j^*>0\) use \(u_j^*\) copies of \(1-z^j\).
If \(u_j^*<0\) use \(-u_j^*\) copies of \((1-z^{j(\lfloor n/j\rfloor+1)})/(1-z^j)\), a cyclotomic product agreeing with \((1-z^j)^{-1}\) through \(n\).
The degree per copy is at most \(n\), and equals \(j\) for \(j>n/2\).
Consequently the constructed product has degree bounded by
\[
 n\sum_{j\le n/2}|u_j^*|+\sum_{n/2<j\le n}j|u_j^*|
     \ll n\lambda^{n/2}+\lambda^n\ll\lambda^n .
\]
This product agrees with \(W\) through \(n\), which gives the required centered coefficients by division.
This proves (15), and its lower bound gives (16) after enlarging the constant for bounded \(n\).
The construction through \(n\) makes no prescription at later indices.

<a id="limits"></a>
## What remains to be constructed

The conditions at the primes involve one common product, and (6) alone gives no control of the signed lifts.
For example, consider \(k=\lfloor d/4\rfloor\), two distinct primes of size comparable to \(\mu^{-1/2}\), periods at most \(k/2\), and at most \(\mu^{-C_1}\) exceptional classes per prime for a fixed \(C_1>0\).
The two power images have degree \(d\) and measures \(O(\sqrt\mu)\) on the inputs of (4).
The first two costs on the first line of (4) are \(O_{C_1}(\log(1/\mu))=o(G)\).
A simultaneous choice with \(\log(1+\|c\|_2)=o(G)\) would thus suffice, including the case \(B<M/2\).
The second line also allows many nonzero carries when \(\log B\) and \(\log(1+J)\) are both \(o(G)\).
The first unsupported step is the existence of suitable profiles and a common product with the required control on the same quotient on a subsequence of every shrinking record sequence.
The examples above test particular choices at positive measure bounded away from zero.

## Assessment history

### Decision modular-profiles

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:09 |
| status | proved |
| reason | I adopt (1)–(18) and the application after R2864. I checked the progression decomposition of each tuple of residues, the count of integer carry vectors after fixing all profiles, and why the Salem calculation has positive limiting measure. The common cyclotomic factor of degree five in the example meets both modular conditions, while the centered bound uses exponentially larger degree. Existence of a comparison with low carry costs on shrinking records remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C993 v4](#statement) | An upper bound from simultaneous modular profiles and signed carries, the common product test and a degree obstruction for a centered lift. |
| argument | [Progressions](#estimate) | Logarithmic height from the carries or their changes. |
| argument | [Prime conditions](#digits) | Exact tests for one common product. |
| argument | [Later indices](#high) | Constraints on the degree and actual coefficient sizes. |
| argument | [Carry vectors](#count) | Upper and lower counts at fixed profiles. |
| argument | [Distinct periodic tests](#example) | Two periods over the integers and periods modulo different primes. |
| argument | [Uniqueness](#rigidity) | The two congruences and the whole initial interval. |
| argument | [Overlapping periods](#salem) | Actual opposite signed carries in a Salem family. |
| argument | [Centered bound](#degree) | Exponential degree requirement and matching order. |
| argument | [Application](#limits) | Cost still required for the original problem. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circle formula at boundary roots. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic degree and factorization. |
| dependency | [R1833](../audits/reviews/Yin_R_G1833_v1.md#finding) | Recorded Chinese remainder statement and elementary divisibility check. |
| dependency | [C993 v2](Yin_C_G0993_v2.md#statement) | The height cost of agreement at zero. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The record reduction. |
| dependency | [C933 v186](Yin_C_G0933_v186.md#statement) | Gram determinant scale. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Powering modulo each prime. |
| dependency | [C345 v148](Yin_C_G0345_v148.md#lower) | Expansion in cyclotomic factors and totient bound. |
| dependency | [C345 v685](Yin_C_G0345_v685.md#count) | Count for integer vectors. |
| dependency | [C926 v27](Yin_C_G0926_v27.md#lehmer) | Degree ten comparison. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#cyclotomic) | Reduction of prime power orders. |
| dependency | [C345 v286](Yin_C_G0345_v286.md#statement) | The family for periods fifteen and twenty five. |
| dependency | [C345 v286](Yin_C_G0345_v286.md#salem) | Signature and irreducibility. |
| dependency | [C345 v138](Yin_C_G0345_v138.md#packets) | Geometric polynomial replacing inverse terms. |
| support | [C992 v1](Yin_C_G0992_v1.md#statement) | Periodic trace test for comparison. |
| support | [C345 v1021](Yin_C_G0345_v1021.md#statement) | Related test with squarefree factors. |
| support | [C345 v1021](Yin_C_G0345_v1021.md#cyclotomic) | Earlier largest index argument. |
| support | [R1807](../audits/reviews/Yin_R_G1807_v1.md#finding) | Scope of the degree ten example. |
| support | [R562 v286](../audits/reviews/Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | Review of the Salem family. |
| review | [R2864](../audits/reviews/Yin_R_G2864_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-modular-profiles)
