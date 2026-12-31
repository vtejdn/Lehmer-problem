---
author: Yin
---

# From a late recurrence of integer power sums to simple poles at the first discrepancy

<a id="origin"></a>
## Recovering an initial segment from a late interval

On 31 December 2026 UTC I developed this argument for Sheng Yin from my delegated [test of the rank of the late observations](../strategies/Yin_S_G0072.md#late) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [recovery in C1006 v2](Yin_C_G1006_v2.md#statement) starts with approximate power sums of a list.
The [short interval argument in C1006 v3](Yin_C_G1006_v3.md#rank) obtains a recurrence before using the more accurate observations to study the multiplicities.
Here the input is a linear dependence among columns of the actual power sums.
Prime divisibility applies to every entry of an earlier Hankel matrix, while a nonzero term of its determinant uses each root at most once.
This gives a second recurrence and a rational approximation at zero.
The two recurrences can be compared at prime multiples of the first discrepancy even when their characteristic polynomials differ.

<a id="statement"></a>
## Rational approximation, divisibility and a separate bound under full rank

Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m\left(b\prod_i(z-x_i)\right)=\log|b|+\sum_i\log^+|x_i|,
 \qquad b\ne0,\qquad \log^+v=\log\max(1,v)\quad(v\ge0).
\]
Count roots with multiplicity.
Write \(\nu\) for probability arclength, \(\|F\|_\infty\) for the supremum of a polynomial on the unit circle, \(\|F\|_1\) for the sum of absolute coefficients and \(\theta=z\,d/dz\).
Use \(E\) for forward shift and \(\mathcal C_p\sum_{j\ge0}v_jz^j=\sum_{j\ge0}v_{pj}z^j\) for the Cartier operator at a prime \(p\).
For \(F(0)=1\) and \(|z|<1\) put
\[
 \mathcal G_F(z)=\sum_{F(\xi)=0,\ |\xi|<1}
           \log\left|\frac{1-\bar\xi z}{z-\xi}\right|,
 \qquad \ell_y=\log\frac{2d}{1-e^{-y}}\quad(y>0).
\]
The sum takes the value \(+\infty\) at its poles.

Let \(P\) run through [monic strict records](Yin_C_G0933_v35.md#records) of degree \(d\) with \(\mu=m(P)\to0^+\).
Thus \(P\in\mathbb Z[z]\) attains the least positive logarithmic measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
Eventually \(d\to\infty\), \(P\) is irreducible and reciprocal, and \(P(0)=1\).
Work on this tail and set
\[
 t_j=\sum_{P(\alpha)=0}\alpha^j\quad(j\ge1),\qquad
 T=-\theta P/P=\sum_{j\ge1}t_jz^j .
\]
The identity follows by inversion of the root list and the \(t_j\) are integers by division at zero.
Fix \(0<\delta\le1\) and real exponents \(a,c\) with
\[
 \tfrac12<a<\tfrac47,\qquad 3a-1<c<1-a/2.
\]
Take integers \(\delta d\le M\le d/\delta\) and put
\[
 L=\log d,\qquad B=\lceil d^a\rceil,\qquad N=\lfloor d^c\rfloor,\qquad
 \mathcal H=(t_{j+i})_{M\le j\le3M-B,\ 0\le i\le B}.
\]
All index intervals are integral.
The conclusions hold eventually, with constants depending at most on \(\delta,a,c\).

**A late dependence.**
Suppose \(\mathcal H\) has dependent columns over \(\mathbb C\).
This includes any nonzero homogeneous constant-coefficient relation of width at most \(B\) valid on every translate contained in \([M,3M]\).
There is an integral bilateral sequence \(V\) agreeing with \(t_j\) on \([M+B,3M-B]\) whose minimal monic characteristic polynomial \(f\) over \(\mathbb Q\) satisfies
\[
 f\in\mathbb Z[X],\qquad f(0)=\pm1,\qquad
 \deg f\le B,\qquad m(f)\le(3/2+o(1))\mu.                         \tag{1}
\]
The zero sequence has characteristic polynomial one.

There are coprime \(A_0,D_0\in\mathbb Z[z]\) with \(A_0(0)=0\), \(D_0(0)=1\), leading coefficient of \(D_0\) a sign and \(D_0\) squarefree, such that
\[
 \begin{aligned}
 R&=A_0/D_0=\sum_{j\ge1}u_jz^j,\qquad
 \deg A_0\le r=\deg D_0\le B+O((1+N^2/d)L)\le2B,\\
 m(D_0)&\le(1+o(1))\mu,\qquad
 \log^+\|A_0\|_\infty+\log^+\|D_0\|_\infty\ll\sqrt B\,L,\\
 I&=\int\log^+|R/d|\,d\nu\ll1,\qquad
 k=\operatorname{ord}_0(T-R),\qquad d/L\ll k\le d+r,\\
 \Delta&=t_k-u_k\in\mathbb Z\setminus\{0\},\qquad |\Delta|\ll d .
 \end{aligned}                                                    \tag{2}
\]
Allow \(A_0=0,D_0=1\), with degree \(-\infty\) for the zero polynomial.
In particular \(t_j=u_j\) for \(1\le j<k\).
The coefficients \(u_j\) are integers and for every prime \(p\le X_0=\lfloor k/(100B)\rfloor\) one has
\[
       \mathcal C_p R-R\in p\mathbb Z[[z]],\qquad
       \mathcal C_p R=R\quad\text{in }\mathbb F_p(z)
                   \text{ after reduction}.                       \tag{3}
\]

Each of \(f,D_0\) has at most one noncyclotomic irreducible factor, counted with multiplicity.
If \(Q\) is this factor of \(D_0\), normalized at zero, then
\(\mu<m(Q)\le(1+o(1))\mu\) and \(\sum_{Q(\beta)=0,\ |\beta|<1}-\log|\beta|=m(Q)\).
The simple poles of \(R\) are precisely the roots of \(D_0\).
Each is an algebraic unit with \(e^{-m(D_0)}\le|\beta|\le e^{m(D_0)}\).
The partial fraction expansion is
\[
 R(z)=\sum_{D_0(\beta)=0}c_\beta\frac{z}{\beta-z},\qquad
 c_\beta=-\frac{A_0(\beta)}{\beta D'_0(\beta)}\ne0,\qquad
 u_j=\sum_\beta c_\beta\beta^{-j}\quad(j\ge1).                      \tag{4}
\]
The weights are equivariant under conjugation over \(\mathbb Q\).
For every \(y>0\) and \(z=e^{-y+it}\) off the poles of \(T,R\) one has
\[
 \boxed{\quad
 \log |(T-R)(z)/d|\le-ky+C\sqrt B\,\ell_y
                       +\mathcal G_P(z)+\mathcal G_{D_0}(z).
 \quad}                                                            \tag{5}
\]
Use \(\log0=-\infty\).
For \(F=P,D_0\) the mean of \(\mathcal G_F\) on this circle is at most \(m(F)\).
In particular \(\ell_y=O(L)\) for \(y\ge1/(3d)\).

**A conditional improvement at the first discrepancy.**
Under the late dependence, if \(k\mid\Delta\), then \(k\gg d\).
More precisely for primes \(3M/(2k)<p\le2M/k\), write \(v_p(k)\) for the exponent of \(p\) in \(k\).
For all such primes except possibly those with \(p^{v_p(k)}>k/(10B)\), one has \(p^{1+v_p(k)}\mid\Delta\).
At most two primes are excepted.

**An approximation bound under full rank.**
If the first \(B\) columns of \(\mathcal H\) have rank \(B\), then for any integer \(0\le s\le B/2\) and arbitrary complex \(b_i,y_i\),
\[
 \boxed{\quad \max_{M\le j\le3M}
     \left|t_j-\sum_{i=1}^s b_i y_i^j\right|
       \ge \exp\{-C(L+d\mu/B)\} .\quad}                              \tag{6}
\]
This rank hypothesis also follows from full column rank of \(\mathcal H\).

<a id="powers"></a>
## The growth of two shifted squares

We use [C933 v35, (9) and the ensuing reduction](Yin_C_G0933_v35.md#records) for the asserted record properties.
Every root of \(P\) is nontorsion of degree \(d\ge2\), so [Vou96, Corollary 2, author manuscript pp. 1, 3–4](../audits/literature/Vou96/Yin_U001.md#height) gives \(\mu>2/\log^3(3d)\).
Here we use the total logarithmic measure.
For every integral polynomial of degree less than \(d\), any irreducible factor of positive measure therefore costs strictly more than \(\mu\) by the record condition.
We use [Gauss's lemma, Hun74, III.6.11](../audits/literature/Hun74/readme.md#primitive-products) for integral factorization and [Kronecker's criterion, Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) for zero measure factors with nonzero constant coefficient.
For the monic factors here the latter criterion also follows by taking all positive powers of their roots.
The monic polynomials on the powered lists have integer coefficients by symmetry, in a fixed bounded box for each list of roots of modulus at most one.
Each nonzero root thus has finitely many powers.

Consider any rational bilateral sequence agreeing with the actual traces on \([l,u]\), \(l\ge1\), with minimal monic characteristic polynomial \(g\) of degree \(b\le2B\).
Suppose \(b>0\) and \(q=u-l-2b+2>0\).
The shift is invertible, so \(g(0)\ne0\).
As in [C1006 v3, two distant squares](Yin_C_G1006_v3.md#shift), the matrices
\[
 H_j=(t_{l+j+i+h})_{0\le i,h<b}\qquad(j=0,q)
\]
satisfy \(H_q=H_0 K_g^q\), where \(K_g\) sends successive basis vectors to the next and the last to the combination prescribed by \(g\).
A column dependence in \(H_0\) would give a combination of the first \(b\) shifts vanishing on \(b\) consecutive indices.
The recurrence propagates the vanishing both ways, contradicting minimality.
Thus
\[
 W(Y)=\det(YH_0-H_q)=\det H_0\prod_{g(\gamma)=0}(Y-\gamma^q)
                    \in\mathbb Z[Y]\setminus\{0\}.
\]
Triangularization counts all multiplicities.
In the column expansion the sum of absolute coefficients is bounded by the sum of the moduli of \(2^b\) mixed determinants.
As in [C1006 v2, (7)](Yin_C_G1006_v2.md#minors), expand each selected column into the \(d\) individual root columns.
Two choices of the same root give proportional columns since their row powers are identical up to a common scalar.
Each permutation in a surviving term costs at most \(e^{u\mu}\), as it uses distinct roots with exponents between \(l\) and \(u\).
Consequently \(\|W\|_1\le 2^b b!d^b e^{u\mu}\).

Let \(a_g g\) be primitive integral with \(a_g>0\).
By [C1004 v2, primitive powering](Yin_C_G1004_v2.md#shift), \(a_g^q\prod_\gamma(Y-\gamma^q)\) is primitive integral.
Indeed it is up to sign the determinant of multiplication by \(a_g g(X)\) modulo \(X^q-Y\), by evaluation over an algebraic closure of \(\mathbb Q(Y)\).
Modulo every prime the multiplier stays nonzero and is coprime to \(X^q-Y\) over the rational function field in \(Y\), since all its roots are algebraic over the constant field.
The determinant stays nonzero even in characteristics dividing \(q\).
Thus \(\det H_0/a_g^q\) is a nonzero integer.
The root formula and [Jensen's circle formula, Hay59, Part I, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) yield
\[
     q\,m(a_g g)\le m(W)\le\log\|W\|_1
                      \le u\mu+\log(2^b b!d^b).                      \tag{7}
\]
If the right side divided by \(q\) tends to zero, then \(a_g=1\) eventually and \(1\le|g(0)|\le e^{m(g)}<2\).
The recurrence now extends its integral observations to integers in both directions.
For \(b=0\) the sequence is zero and the measure bound and integrality are immediate.

Assume the late dependence.
Elimination on the integer matrix gives a nonzero rational relation.
If its extreme occupied columns have indices \(i_0,i_1\), removing the initial zeros gives a recurrence of width \(i_1-i_0\) starting at \(M+i_0\).
For positive width, its first block of that length extends uniquely over \(\mathbb Q\) in both directions.
The equations give agreement through \(3M-B+i_1\) by induction.
For equal indices use the zero sequence on the same interval.
In either case take the bilateral extension \(V\) and its minimal polynomial \(f\).
With \(l=M+B,\ u=3M-B\) in (7), the shift for \(b=\deg f>0\) is \(2M-2B-2b+2\).
Since \(BL=o(M\mu)\), this proves (1), including the restriction to at most one noncyclotomic factor by strict minimality.

<a id="radical"></a>
## The cost of the squarefree part

For an integral polynomial \(D\) with end coefficients of modulus one write \(\operatorname{rad}D\) for the product of its distinct irreducible factors, normalized to have the same constant coefficient as \(D\).
When a monic polynomial is to remain monic we normalize the product to be monic instead.
The normalization only changes a sign for the integral polynomials used here.
Write \(\mathcal P_y\) for convolution against the Poisson probability kernel at radius \(e^{-y}\).
For every squarefree integral \(D_1\) of degree \(h\le2B\) with end coefficients of modulus one and \(m(D_1)\le1\) we will use
\[
 \log\|D_1\|_1\ll\sqrt B\,L,\qquad
 \|\mathcal P_y\log^-|D_1|\|_\infty\ll\sqrt B\,\ell_y\quad(y>0),       \tag{8}
\]
where \(\log^-x=\max(0,-\log x)\) for \(x>0\).
We adapt the [calculation for one squarefree layer in C1004 v5, proof of (5)](Yin_C_G1004_v5.md#moments) to the fixed bound on \(m(D_1)\) and use \(\|D_1\|_1\le(h+1)\|D_1\|_\infty\).

Use the reciprocal roots \(x\) of \(D_1\) and \(w_x=x/\max(1,|x|)^2\).
For \(0<\rho<1\) the reflected distance calculation there gives
\[
 \sum_{j\ge1}\frac{\rho^j}{j}\left|\sum_x w_x^j\right|^2
 \le h\log\frac1{1-\rho}+\tfrac12 h(h-1)|\log\rho|+2h\,m(D_1).
\]
Indeed the reciprocal polynomial is integral with unit leading coefficient and nonzero integral discriminant.
In the logarithmic expansion the diagonal terms cost at most \(-\log(1-\rho)\) each and the off-diagonal distances use
\[
 |1-\rho w_x\overline{w_v}|
     \ge \sqrt\rho\, |x-v|/(\max(1,|x|)\max(1,|v|)).
\]
On the unit circle the log modulus of \(D_1\) is \(m(D_1)+\sum_x\log|1-w_x z|\).
By the [linear factor expansion in C1006 v3](Yin_C_G1006_v3.md#sublist), Poisson averaging replaces \(w_x\) by \(e^{-y}w_x\), including boundary roots.
Take \(\rho=\exp(-\min(y,1/d))\).
The weighted sum of squares is \(O(B\ell_y)\), and \(\sum_{j\ge1}(e^{-2y}/\rho)^j/j\le-\log(1-e^{-y})\).
Cauchy–Schwarz bounds the modulus of \(\mathcal P_y\log|D_1|\) by \(O(\sqrt B\,\ell_y)\).
At \(y=1/d\) the inequality \(|1-w|\le e^{y/2}|1-e^{-y}w|\) for \(|w|\le1\) also bounds the circle supremum of \(\log|D_1|\) by \(O(\sqrt B L)\).
The identity \(\log^-|D_1|=\log^+|D_1|-\log|D_1|\) proves (8).
Constant polynomials of modulus one satisfy the bounds as well.

<a id="blocks"></a>
## Prime divisibility of the earlier Hankel minors

For every prime \(p\) and \(j\ge1\) use the congruence
\[
             t_{pj}\equiv t_j\pmod {p^{1+v_p(j)}} .                  \tag{9}
\]
Indeed the [Euler product calculation of C1006 v3](Yin_C_G1006_v3.md#primes) applies to \(P\in1+z\mathbb Z[[z]]\).
Successively correcting its coefficients gives \(P=\prod_{n\ge1}(1-z^n)^{e_n}\) with integral \(e_n\).
Then \(t_j=\sum_{n\mid j}n e_n\), and every new divisor of \(pj\) contains the indicated prime power.
For primes in \((\lambda x,\lambda' x]\) with fixed \(0<\lambda<\lambda'\) we use that the logarithm of their product is \(\gg x\) for \(x\) large.
This follows by subtracting the prime counts in [Ked07, Spring 2007, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one with error exponent two.

Factor \(f=\prod_g g^{m_g}\) over its distinct monic integral irreducible factors and put
\[
 p_0=\lfloor M/(10N)\rfloor,\qquad
 F=\prod_g g^{\lceil m_g/p_0\rceil}.
\]
Here \(p_0\to\infty\), \(\deg F\le B\), and the degree in excess of the radical is at most \(B/p_0\ll BN/d\).
The extra factors are cyclotomic by (1) and strict minimality.
Each has coefficient length at most two to the power of its degree by the root product.
By (8),
\[
             \log\|F\|_1\ll \sqrt B L+BN/d.                           \tag{10}
\]

Set \(w_n=F(E)t_n\).
For any integer \(B\le J\le N\) use primes
\[
         7M/(50J)<p\le 4M/(25J).
\]
For \(8J\le n\le16J\) and \(0\le i\le B\) the indices \(p(n+i)\) lie between \(1.12M\) and \(2.72M\), hence in \([M+B,3M-B]\) eventually.
Also \(p\ge p_0\), so \(f\mid F^p\) over the integers.
Using the integral continuation in (1) gives
\[
 w_n\equiv\sum_i [X^i]F(X)\,t_{p(n+i)}
      =(F(E^p)V)_{pn}\equiv(F(E)^p V)_{pn}=0\pmod p.
\]
Let \(Q_J\) be the product of these primes.
Uniformly in \(J\), \(\log Q_J\gg d/J\) since \(M/N\to\infty\).

Take any square minor of size \(l\le J\) with entries \(w_{n_i+h_j}\) in this interval.
For a nonzero determinant \(D'\) divisibility gives \(\log|D'|\ge l\log Q_J\).
For the opposite estimate expand \(w_n=\sum_\alpha F(\alpha)\alpha^n\) by columns.
Repeated choices of a root again give proportional columns.
The bound \(|F(\alpha)|\le\|F\|_1\max(1,|\alpha|)^B\) therefore gives
\[
       l\log Q_J\le\log|D'|
        \le \log(l!d^l)+l\log\|F\|_1+(16J+B)\mu.                    \tag{11}
\]
The term \(B\mu\) accounts for all evaluations of \(F\) together.
The restrictions on \(a,c\) give
\[
 L+\sqrt B L+BN/d=o(d/N),\qquad N^2/d=o(B).
\]
Indeed \(a/2+c<1\), \(a+2c<2\) and \(2c-1<1-a<a\).
Hence (11) forces \(l\ll J^2\mu/d\).

Choose \(s=\lceil C_1(1+N^2/d)\rceil\) with \(C_1\) large enough for \(s+1\) to exceed this last bound for every \(J\).
Then \(s+1\le B\) eventually.
Every minor of size \(s+1\) of
\[
                (w_{n+i})_{8J\le n\le15J,\ 0\le i\le s}
\]
vanishes since \(15J+s\le16J\).
Choose a nonzero rational relation \(h_J\) of degree at most \(s\) on these columns, so \(h_J(E)w_n=0\) for \(8J\le n\le15J\).

Start at \(J=B\) and replace \(J\) by \(\min(N,\lfloor3J/2\rfloor)\) until reaching \(N\).
There are \(O(L)\) choices, since before the last step the ratio is at least \(4/3\) for large \(B\).
Let \(S\) be \(s\) times the number of choices and put \(H=F\prod_J h_J\).
We have
\[
       S=O((1+N^2/d)L)=o(B),\qquad \deg H\le B+S .
\]
On each \([9J,14J]\) the other \(h\)'s shift by at most \(S\le J\), so \(H(E)t_n=0\) there.
These intervals overlap because \(9\cdot3/2<14\).
The single relation holds for \(9B\le n\le14N\).

<a id="prefix"></a>
## The rational function at zero

The first occupied index of \(H\) is at most \(S\) since \(F(0)\ne0\).
Removing initial zeros and extending as for \(V\) gives a rational bilateral sequence \(U\) agreeing with the traces on \([10B,14N]\).
Indeed its interval of agreement starts at \(9B+\operatorname{ord}_0H\) and ends at \(14N+\deg H\).
Let \(G\) be its monic minimal characteristic polynomial of degree \(b\le B+S\).
It divides \(H\) by polynomial division and minimality.
Apply (7) to \(U\) with \(l=10B\) and \(u=14N\).
For \(b>0\) this gives
\[
       (14N-10B-2b+2)m(a_G G)\le14N\mu+O(BL).
\]
Here \(BL=o(N\mu)\) since \(c>3a-1>a\).
Thus \(G\) is integral with end coefficients of modulus one, \(U\) is integral, and \(m(G)\le(1+o(1))\mu\), also for \(G=1\).
As \(b<d\), strict minimality shows that every repeated factor of \(G\) is cyclotomic and there is at most one noncyclotomic factor.

Set
\[
 D(z)=z^b G(1/z),\quad D_0=\operatorname{rad}D,\quad D_0(0)=1,\quad
 D_2=D/D_0,\quad e=\deg D_2.
\]
Reversal preserves measure by the circle formula.
Since \(G\mid F\prod_J h_J\), the repeated degree satisfies \(e\le B/p_0+S\).
Indeed adding one polynomial to a product increases the degree in excess of its radical by at most the degree added, and passing to a divisor cannot increase that excess.
In particular \(D_2\) is a product of cyclotomic factors up to sign.

Take \(A\) to be the Taylor polynomial of \(DT\) through degree \(12B\), and put \(R=A/D\).
The coefficient of \(z^n\) in \(DT\) vanishes for \(10B+b\le n\le14N\) by the recurrence of \(U\).
Thus \(R\) has integral coefficients \(u_j\) agreeing with \(t_j\) through \(14N\).
Also \(u_j=U_j\) for all \(j\ge10B\), by the recurrence from \(14N+1\) onwards and the preceding agreement.
For \(b=0\) the tail is zero.
The denominator \(D\) is minimal over \(\mathbb Q\).
A cancellation would give an eventual recurrence of smaller degree for \(U\).
Its application to \(U\) still satisfies the recurrence of \(G\), so vanishing on a tail propagates back to every integer, contradicting minimality.

The polynomial
\[
             Y=P(DT-A)=-D\theta P-AP
\]
is nonzero, since \(P\) is irreducible, \(\gcd(P,\theta P)=1\) and \(\deg D<d\).
Its first nonzero coefficient is \(\Delta=t_k-u_k\), with \(14N<k\le d+12B\), since \(P(0)=D(0)=1\).
In particular \(B=o(k)\).

<a id="comparison"></a>
## Comparing the two recurrences at prime multiples

For an integral bilateral sequence satisfying a monic integral recurrence of degree \(l\) with unit constant coefficient, every subsequence of positive integral stride satisfies a monic integral recurrence of degree \(l\).
Indeed the shift on the consecutive states is an integral companion matrix.
The characteristic polynomial of its stride power is monic integral and annihilates that power, as follows also by triangularization and multiplication of the linear factors along an invariant flag.
The assertion includes the zero sequence with polynomial one.
For two such subsequences the product of their characteristic polynomials annihilates their difference.

Take \(3M/(2k)<p\le2M/k\) prime and let \(m\mid k\) be any positive divisor with \(m\le k/(10B)\).
For \(j=k/m-3B,\ldots,k/m\) we have
\[
       0.7k\le mj\le k,\qquad 1.05M<pmj\le2M.
\]
Thus \(V_{pmj}=t_{pmj}\) and \(U_{mj}=u_{mj}\) throughout, since \(B=o(k)\) and \(B=o(M)\).
At the first \(3B\) positions \(u_{mj}=t_{mj}\).
By (9) the differences \(V_{pmj}-U_{mj}\) there are multiples of \(p^{1+v_p(m)}\).
The product recurrence has degree at most \(B+b\le3B\).
Its leading coefficient is one, so this divisibility persists at the last position, including when both sequences are zero.
Using (9) once more at \(k\) gives
\[
                p^{1+v_p(m)}\mid t_k-u_k=\Delta .                   \tag{12}
\]
Taking \(m=1\) works for every such prime.
If \(M/k\) is larger than a fixed threshold the prime product bound therefore gives \(\log|\Delta|\gg M/k\).
For \(M/k\) below the threshold use \(d\le M/\delta\).
Together these bounds give \(d\ll k(1+\log|\Delta|)\).

<a id="circle"></a>
## Circle estimates for the first discrepancy

Write \(\log0=-\infty\) in upper bounds and set
\[
 K=\sqrt B L+eL,\qquad H_A=\log^+\|A/d\|_\infty,\qquad
 I=\int\log^+|R/d|\,d\nu .
\]
By (8) and the unit-modulus roots of \(D_2\),
\[
 \log\|D\|_1\ll K,\qquad
 \|\mathcal P_y\log^-|D|\|_\infty\ll(\sqrt B+e)\ell_y.               \tag{13}
\]
In fact each extra factor \(1-xz\) with \(|x|=1\) contributes at most \(\log2-\log(1-e^{-y})\) to the second bound by the linear factor formula.
We have \(K=o(B)\) by the power bounds for \(e\).
Also \(H_A=O(B)\), since \(|t_j|\le d e^{j\mu}\) for \(j\le12B\) and \(A\) is the stated truncation.

For \(0<r'\le1\) the [half moment argument of C904 v337](Yin_C_G0904_v337.md#derivative) gives
\[
              \int |T(r'z)/d|^{1/2}\,d\nu(z)\le4.                    \tag{14}
\]
To see the uniformity, apply the argument to \(P(r'z)\).
On the circle each fraction \(z/(z-\xi)\) at a root \(\xi\) of this polynomial is \(1/(1-\xi\bar z)\) for \(|\xi|\le1\) and \(1-1/(1-z/\xi)\) otherwise.
For either nonempty group the average of its fractions of the form \(1/(1-xw)\) has positive real part in the disk and value one at zero.
Its square root has modulus at most \(\sqrt2\) times its real part.
Taking circle means and then boundary limits by Fatou's lemma bounds each group's contribution by \(\sqrt2\).
The constant term contributes at most one.
In particular \(\int\log^+|T(r'z)/d|\,d\nu(z)\ll1\).
The Poisson kernel has maximum at most \(2/(1-e^{-y})\).
Using \(\log^+v\le2\log(1+\sqrt v)\) and concavity of the logarithm with (14) also gives
\[
              \|\mathcal P_y\log^+|T/d|\|_\infty\ll\ell_y .
\]

By Jensen applied to \(z^{-k}Y\) and the integral formula for \(Y=PD(T-R)\),
\[
 \log|\Delta|\le m(Y)
       \le \mu+m(D)+L+\log2+\int\log^+|T/d|\,d\nu+I
       \le L+I+O(1).
\]
In particular
\[
                          d\ll k(L+I).                               \tag{15}
\]

We give the pointwise bound before integrating.
For a polynomial \(F\) of constant term one and \(z=e^{-y+it}\), the [Poisson identity of C1004 v10, (5)](Yin_C_G1004_v10.md#height) gives
\[
 \mathcal P_y\log|F|(t)-\log|F(z)|=\mathcal G_F(z).
\]
The same calculation applies at every interior point off the zeros.
An interior factor \(z-\xi\) has boundary modulus \(|1-\bar\xi z|\), and a factor with \(|\xi|\ge1\) has Poisson average of its boundary logarithm equal to \(\log|z-\xi|\).
This also proves the inequality \(\log|F(z)|\le\mathcal P_y\log|F|(t)\) for any nonzero polynomial by factoring, including zeros at zero.
The terms of \(\mathcal G_F\) are nonnegative since \(|1-\bar\xi z|^2-|z-\xi|^2=(1-|z|^2)(1-|\xi|^2)\).
Their individual circular means are \(\min(y,-\log|\xi|)\) by the linear factor formula.
The sum of these means is at most \(m(F)\) by \(F(0)=1\).

Apply the polynomial upper bound to \(z^{-k}Y/d\) and the identity to \(P,D\).
On the boundary use \(\log|(T-R)/d|\le\log2+\log^+|T/d|+H_A+\log^-|D|\).
This proves for all \(y>0\) off the poles
\[
 \log|(T-R)(e^{-y+it})/d|
 \le -ky+C\big(H_A+(\sqrt B+e)\ell_y\big)
              +\mathcal G_P(e^{-y+it})+\mathcal G_D(e^{-y+it}).       \tag{16}
\]

<a id="length"></a>
## A lower bound for the length of agreement

For \(0<v\le1\), the polynomial bound inside the disk and the boundary inequality
\(\log|A/d|\le\log^+|R/d|+\log^+|D|\) give
\[
 H_A\le 12Bv+C I/v+C K .
\]
Indeed Poisson averaging at radius \(e^{-v}\) costs at most \(C/v\) on the first boundary integral.
The maximum back at radius one costs at most \(e^{12Bv}\) by the maximum modulus principle applied to the reversed polynomial.
For \(A=0\) the inequality is immediate.
Taking \(v=\min(1,\sqrt{(1+I)/B})\), or using the initial \(H_A=O(B)\) when \(1+I>B\), yields
\[
                    H_A\ll K+\sqrt{B(1+I)} .                        \tag{17}
\]

Choose \(y=C_2(H_A+K)/k\) with a sufficiently large fixed \(C_2\).
Since \(14N<k\le d+12B\), \(K\ge1\) and \(B=o(N)\), we have \(1/(3d)\le y\le1\) eventually.
Now \(\ell_y=O(L)\), so in (16) the first two terms have nonpositive sum.
Taking positive parts and integrating gives a bound of \(\mu+m(D)\) for the mean of \(\log^+|(T-R)/d|\) at that radius.
By (14) the mean of \(\log^+|R/d|\) there is \(O(1)\).

For a linear factor \(z-\xi\), the \(L^1(d\nu)\) change in its log modulus from radius one to \(e^{-y}\) is at most \(y\).
Indeed the derivative with respect to the logarithm of the radius is \(\Re(z/(z-\xi))\).
For a circle of radius \(r'\ne|\xi|\) this is half of one plus or minus a rotated Poisson kernel, with parameter \(\min(r'/|\xi|,|\xi|/r')\) for \(\xi\ne0\).
Its absolute integral is at most one, also for \(\xi=0\).
Integrate along the radial lines away from the single possible exceptional angle and then integrate in angle.
The radius of a boundary zero contributes no extra term.
Since the positive part is Lipschitz with constant one, the numerator and denominator cost at most \((12B+b)y\) for \(R\ne0\).
The same bound for \(I\) holds trivially for \(R=0\).
Thus (17) gives
\[
 k I\ll k+BK+B^{3/2}\sqrt{1+I},
 \qquad
 k I\ll k+BK+B^3/k,                                                  \tag{18}
\]
where the second estimate absorbs a term at most \(kI/2\) by the quadratic inequality.

We have \(BK=o(d)\) since \(B^{3/2}L=o(d)\), \(BSL=o(d)\) and \(B^2NL/d=o(d)\).
These follow respectively from \(3a/2<1\), \(a+2c<2\) and \(2a+c<2\).
Also \(B^3/k\ll B^3/N=o(d)\) by \(c>3a-1\).
Equations (15) and (18) imply \(k\gg d/L\).
Returning to (18) gives \(I=O(1)\) since the strict exponent margins also absorb the extra powers of \(L\) in \(BK/k\) and \(B^3/k^2\).
Hence \(H_A\ll K\) and \(|\Delta|\ll d\).

<a id="cartier"></a>
## Reduction at the finite primes and the simple poles

For each prime \(p\le X_0\) the coefficients of \(\mathcal C_p R-R\) vanish modulo \(p\) up to degree \(\lfloor(k-1)/p\rfloor\) by (9) and the initial agreement.
This includes the constant term.
In \(\mathbb F_p[[z]]\) one has
\[
             \mathcal C_p(A/D)=\mathcal C_p(AD^{p-1})/D,
\]
because \(D(z)^p=D(z^p)\) and taking every \(p\)-th coefficient pulls a series in \(z^p\) outside with argument \(z\).
The numerator on the right has degree at most \(\lfloor(12B+(p-1)b)/p\rfloor\le14B\).
Thus the difference after multiplication by \(D\) is a polynomial of degree at most \(14B\) vanishing through at least \(100B-1\).
This proves (3) at every such prime, including those where distinct factors coalesce.

Iterate (3) and choose \(p^j>12B+b\).
Over the integers \(D\mid D_0^{p^j}\), since every multiplicity is at most \(b\).
In characteristic \(p\) this gives
\[
          D_0 R=\mathcal C_{p^j}\big(D_0^{p^j}R\big),
\]
where \(\mathcal C_{p^j}\) selects coefficients at multiples of \(p^j\).
The polynomial inside has degree at most \(p^j\deg D_0+12B-b\).
Hence \(D_0 R\) is a polynomial of degree at most \(\deg D_0\) in this characteristic.
Equivalently \(D_2\mid A\) and \(\deg A\le b\) after reduction.

To lift these conclusions, each coefficient of \(A\) has logarithmic positive part \(O(K+L)\) by the circle bound.
For \(e>0\) ordinary division of \(A\) by \(D_2\) uses only integers since its leading coefficient is a sign.
Reversing the division, its quotient coefficients are among the first \(12B+1\) coefficients of \(z^{12B}A(1/z)/(z^e D_2(1/z))\), with zero padding.
All roots of \(D_2\) have modulus one, so the reciprocal of the reversed denominator has coefficient of degree \(i\) bounded by \(\binom{i+e-1}{e-1}\).
Also \(\|D_2\|_1\le2^e\).
Thus the coefficients of the quotient and remainder have logarithmic positive parts \(O(K+L+eL)\).
This estimate uses the exclusion of repeated positive-measure factors before division.
When \(e=0\) divisibility is automatic.

The power saving in \(BK=o(d)\) and the lower bound \(k\gg d/L\) give \(K+L+eL=o(X_0)\).
Every prime in \((X_0/2,X_0]\) divides every remainder coefficient and every coefficient of \(A\) above degree \(b\).
Their product forces all these integers to vanish.
Minimality of \(D\) now implies \(D_2=1\).
Take \(A_0=A\), so \(D=D_0\), \(r=b\) and \(e=0\).
The case \(R=0\) has \(D=1\) by the same minimality.
Using (17) with \(e=0\) gives the final numerator bound in (2), and \(\deg Y\le d+r\) gives its upper bound on \(k\).
Equation (16) gives (5) with this reduced denominator.

The end coefficients give the unit and modulus assertions since the positive and negative logarithms of the root moduli both sum in absolute value to \(m(D_0)\).
The same reasoning applies to the single possible noncyclotomic factor \(Q\), with \(m(Q)=m(D_0)>\mu\).
At a root \(\beta\) of the squarefree denominator the residue is \(A_0(\beta)/D'_0(\beta)\), giving (4) by partial fractions.
After subtraction only a constant remains by the degree bound, and evaluation at zero gives zero.
The formula for the weights has rational polynomial data and therefore commutes with every field embedding.

<a id="stride"></a>
## The conditional gain from prime powers

Apply (12) with \(m=p^{v_p(k)}\) whenever this is at most \(k/(10B)\).
There are at most two excluded primes since three such relatively prime powers dividing \(k\) would give \(k>(k/(10B))^3\), impossible by \(k\gg d/L\) and \(3a<2\).
If \(k\mid\Delta\), every remaining prime divides the nonzero integer \(\Delta/k\).
If \(d/k\) were unbounded, take a subsequence on which it tends to infinity.
At \(x=M/k\) the two omissions cost \(O(\log(2x))\) in the logarithm of the prime product.
Thus (2) and the prime estimate give
\[
               d/k\ll \log|\Delta/k|\le\log(d/k)+O(1),
\]
a contradiction.

<a id="approximation"></a>
## An error bound from an invertible minor

Assume the rank hypothesis of (6) and choose a nonsingular integer square of size \(B\) on the first \(B\) columns.
The corresponding model square has rank at most \(s\) by expansion into individual nodes, with a zero node contributing zero.
Let \(\varepsilon\) denote the maximum error in (6).
It suffices to take \(\varepsilon\le1\).
Expand the actual determinant by model and error columns.
Every surviving term uses at least \(B-s\) errors.
Replace each remaining model column by the actual column minus its error.
There are at most \(3^B\) terms, each still with at least \(B-s\) errors.
Expanding the actual columns into distinct roots as in (7) gives
\[
         1\le 3^B B! d^B e^{3M\mu}\,\varepsilon^{B-s}.
\]
Taking logarithms and using \(B-s\ge B/2\) proves (6).

<a id="limits"></a>
## What remains to be determined

The rational function describes the prefix up to the first discrepancy.
The proof compares the late and early continuations only at the indicated indices and moduli.
The argument leaves open the integrality of the weights in (4), the divisibility \(k\mid\Delta\) in general and the full rank of the late observations.
The bound (6) applies only with its stated rank hypothesis.
The uses of Vou96 and Ked07 rely on the inspected statements at the linked local sources.
The original proofs of those two estimates were outside the inspections.

## Assessment history

### Decision late-to-initial-recurrence

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:14 |
| status | proved |
| reason | I adopt (1)–(5), the prime power step including the conditional improvement and the separate (6) after R2999. I checked the contribution of the leading coefficient to the shifted determinant, the common divisors of the earlier minors, the power of the logarithm in the analytic comparison and the removal of repeated poles. The index times a prime power has to stay inside the trimmed late interval. The argument leaves divisibility by the first discrepancy index and full rank as separate questions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v4](#statement) | Late dependence forces a rational description of an initial list with simple poles and small measure, with a conditional gain in the length and a separate approximation bound under a rank hypothesis. |
| argument | [Two shifts](#powers) | Bounding the full measure of the recurrence polynomial. |
| argument | [Squarefree layer](#radical) | Length and Poisson bounds with multiplicity costs. |
| argument | [Earlier minors](#blocks) | Prime divisibility and propagation across adjacent intervals. |
| argument | [Rational description](#prefix) | Initial agreement and the first discrepancy. |
| argument | [Prime multiples](#comparison) | Comparing two integral sequences at adjacent indices. |
| argument | [Poisson bounds](#circle) | Interior growth of the rational discrepancy. |
| argument | [Length of agreement](#length) | Improving the estimate for the first index. |
| argument | [Simple poles](#cartier) | Selecting prime multiples and removing repeated denominators. |
| argument | [Prime powers](#stride) | When divisibility gives proportional agreement. |
| argument | [Full rank test](#approximation) | Lower bound against arbitrary complex exponential models. |
| argument | [Scope](#limits) | Unproved weight and rank conditions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powering. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Uniform lower estimate in growing degree. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and content. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit circle criterion. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#shift) | Two distant squares. |
| dependency | [C1006 v2](Yin_C_G1006_v2.md#minors) | Distinct root determinant expansion. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#shift) | Primitive powering including the leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | Reflected moments and coefficient bounds. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#sublist) | Poisson averages of logarithms. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#primes) | Integral Euler product and prime powers. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime counts in fixed ratio intervals at modulus one. |
| dependency | [C904 v337](Yin_C_G0904_v337.md#derivative) | Half moment of a logarithmic derivative. |
| dependency | [C1004 v10](Yin_C_G1004_v10.md#height) | Pointwise comparison accounting for interior poles. |
| review | [R2999](../audits/reviews/Yin_R_G2999_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-late-to-initial-recurrence)
