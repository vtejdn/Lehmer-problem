---
author: Yin
---

# How many terms must a cyclotomic correction of a logarithmic derivative have?

<a id="origin"></a>
## Prescribing a reduction at one prime

On 1 January 2027 UTC I proposed the support test as a strategy delegate for Sheng Yin and developed this proof draft on assignment for [S94](../strategies/Yin_S_G0094.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) with its [full joint scope](../tasks/Yin_T_G0002_v1.md#contract).
The [periodic trace lift in C992 v10](Yin_C_G0992_v10.md#statement) prescribes a rational function modulo a prime by specifying the coefficients over a period.
Here we allow any cyclotomic denominator with any multiplicities.
A coefficient in the expansion at each primitive root detects exactly the roots we have to retain in that order.
The use of a common multiplicity is related to [C883 v17](Yin_C_G0883_v17.md#hasse), which tests zeros of a multiple in characteristic two.
The coordinating researcher suggested the refinement from the exponent two to every exponent greater than one in the count on primitive roots.

<a id="statement"></a>
## Support, joint height and the role of small measure

Use natural logarithms, probability arclength \(\nu\) on the unit circle and \(\log^+u=\log\max(1,u)\) for \(u\ge0\).
For a nonzero polynomial \(A(X)=b\prod_j(X-\alpha_j)\) use the total logarithmic Mahler measure
\[
 m(A)=\int\log|A|\,d\nu=\log|b|+\sum_j\log^+|\alpha_j|.
\]
Roots count with multiplicity, including zero and circle roots with zero contribution.
For Laurent polynomials clear negative exponents by a monomial, which leaves the integral unchanged.
The integral uses the [normalization of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing zeros at the center.
Boundary singularities are logarithmically integrable.

Write \(I(f)=\int\log^+|f|\,d\nu\) for a rational function, ignoring its finite set of poles on the circle.
For \(A=\sum_{i\in\mathbb Z}a_iX^i\) of finite support put \(\operatorname{supp}A=\{i\in\mathbb Z\mid a_i\ne0\}\).
For nonzero rational Laurent polynomials \(A,B\) use the [joint torus height of C904 v309](Yin_C_G0904_v309.md#statement) over \(\mathbb Q\),
\[
 T(A,B)=\int\log\max(|A|,|B|)\,d\nu+
             \sum_{v\ {\rm prime}}\log\max(\|A\|_v,\|B\|_v),
 \qquad \|A\|_v=\max_i|a_i|_v,\qquad |v|_v=v^{-1}.
\]
Here \(|a|_v=v^{-\operatorname{ord}_v(a)}\) for \(a\ne0\) and \(|0|_v=0\).

**Finite inputs.**
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2g\ge2\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Fix a prime \(p>d\) and let bars denote reduction modulo \(p\).
Take any product \(C\) of cyclotomic polynomials up to sign, allowing repetitions and the empty product.
Require \(E\in\mathbb Z[X^{\pm1}]\) to satisfy
\[
 R=dP-XP',\qquad \frac{\bar E}{\bar C}=\frac{\bar R}{\bar P}
                         \quad\text{in }\mathbb F_p(X).
 \tag{1}
\]
Put \(s=|\operatorname{supp}\bar E|\), which is positive since \(\bar R(0)=d\bmod p\ne0\).
For \(a\ge1\) prime to \(p\), let \(b_a\) count the distinct roots of \(\bar P\) of multiplicative order \(a\) in \(\overline{\mathbb F}_p\).
Write
\[
 r=\sum_a b_a,\qquad x=\frac{r\log p}{d}.
\]
For every \(a\) with \(b_a>0\) we have
\[
 \boxed{\qquad
 \frac{b_a}{\varphi(a)}\ge\frac1{s^2},\qquad
 \frac{b_a}{\varphi(a)}\ge c_\epsilon s^{-1-\epsilon}
                     \quad(\epsilon>0).
 \qquad}                                                          \tag{2}
\]
Here \(\varphi\) is Euler's totient and \(c_\epsilon>0\) depends only on \(\epsilon\).

Set \(Y=(PE-CR)/p\) and \(H=T(Y,PC)\).
Then \(Y\) is an integral Laurent polynomial, every root of \(P\) is a simple pole of \(Y/(PC)\), and
\[
 \begin{aligned}
 H&=\mu+I(Y/(PC)),\\
 \big|H-\mu-I(E/(pC))\big|&\le\log 3+\log(1+g/p),\\
 \mu&\gg (1+H)^3 e^{-36H}.
 \end{aligned}                                                     \tag{3}
\]

**Shrinking records.**
Let \(\mathfrak m_j\) be the least positive total logarithmic Mahler measure among all nonzero integer polynomials of degree at most \(j\).
Along any sequence of monic [strict records](Yin_C_G0933_v35.md#records) with \(\mu=\mathfrak m_d<\mathfrak m_{d-1}\) and \(\mu\to0^+\), the hypotheses on \(P\) hold eventually.
Uniformly for all choices in (1), with \(L=\log(1/\mu)\), we then have
\[
 \boxed{\begin{aligned}
 s&\gg (x/\mu)^{1/4}\gg\mu^{-1/3}L^{1/4},\\
 s&\gg_\epsilon (x/\mu)^{1/(2+2\epsilon)}
       \gg_\epsilon \mu^{-2/(3(1+\epsilon))} L^{1/(2+2\epsilon)}
                                      &&(\epsilon>0),\\
 I(E/(pC))&\ge (L+3\log L)/36-O(1).
 \end{aligned}}                                                     \tag{4}
\]
In particular \(s\ge\mu^{-2/3+o(1)}\) in the sense that \(\liminf(\log s)/L\ge2/3\).
Also \(s\le|\operatorname{supp}E|\).
All unmarked implied constants are absolute.

**Sums with repeated poles.**
The bounds in (2) and the first two bounds in (4) also hold with \(s\) replaced by the number \(S\) of summands in any representation
\[
 \frac EC=\sum_{j=1}^S\frac{c_j X^{v_j}}{(1-X^{n_j})^{l_j}}+XJ'(X),
 \qquad c_j,v_j\in\mathbb Z,\quad n_j,l_j\in\mathbb Z_{\ge1},        \tag{5}
\]
where \(J\) has an integral Laurent numerator and a cyclotomic denominator up to sign.
The derivative term can be zero.
There is no restriction on divisibility of \(n_j\) by \(p\).

**Boundary example.**
For every odd prime \(\ell\ge5\) there are examples of (1) at arbitrarily large primes \(p\) with \(p/2<d<2p/3\) and squarefree \(\bar P\).
In these examples \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for every root \(\alpha\) of \(P\) and every integer \(j\ge1\).
They have
\[
 \frac{b_a}{\varphi(a)}=\frac2{\ell-1}\quad(b_a>0),\qquad
 s=|\operatorname{supp}E|=\ell,\qquad I(E/(pC))\le\log5.             \tag{6}
\]
The support required by (2) therefore grows as \(\ell\to\infty\) even when one can choose an integral lift of bounded circle cost.
The polynomials in this construction can have arbitrarily large \(\mu\).

<a id="primitive"></a>
## Nonzero values on primitive roots

Let \(K\) be an algebraically closed field of characteristic zero or of characteristic prime to \(a\).
Write \(U_a\) for the primitive \(a\)-th roots in \(K\).
If a Laurent polynomial with at most \(s\) terms is nonzero somewhere on \(U_a\), the fraction of \(U_a\) on which it is nonzero is at least
\[
                        s^{-2}\quad\text{and}\quad
                        c_\epsilon s^{-1-\epsilon}.                 \tag{7}
\]
We give a proof allowing arbitrary coefficients in \(K\).

For \(n\mid a\) the \(n\)-th roots form a cyclic group of size \(n\).
Indeed \(X^n-1\) has \(n\) distinct roots, and for each prime power \(q^v\) exactly dividing \(n\) there is a root of order \(q^v\) since \(X^{q^{v-1}}-1\) has fewer than \(q^v\) roots.
The product of these elements of coprime orders has order \(n\).
On this full group a sum of \(k\) distinct monomials modulo \(n\) with nonzero coefficients is nonzero on at least a fraction \(1/k\).
Indeed if \(\zeta\) generates the group, the evaluations at \(k\) consecutive powers of \(\zeta\) form a nonsingular system in the coefficients.
After absorbing the initial powers into the coefficients, the matrix has the powers \(0,\ldots,k-1\) of the \(k\) distinct bases \(\zeta^{e_i}\) for the chosen exponents \(e_i\).
Its transpose evaluates a polynomial of degree less than \(k\) at \(k\) distinct points and has trivial kernel.
Count all \(n\) cyclic intervals of length \(k\), each containing a nonzero value and each nonzero value counted \(k\) times.
The same proof works on a coset by rescaling the coefficients.

Fix \(\epsilon>0\) and put \(\beta=1+\epsilon\).
For each prime \(q\) define
\[
 \gamma_q=\min\left\{1,\ \frac{(q/2)^\beta}{q-1},
             \min_{1\le k\le q/2,\ k\in\mathbb Z}
                    \frac{(q-k)k^{\epsilon}}{q-1}\right\}.
\]
All \(\gamma_q\) are positive and \(\gamma_q=1\) for all sufficiently large \(q\).
Indeed \((q/2)^\beta/(q-1)\) tends to infinity.
In the last minimum \(k=1\) gives one, \(k^\epsilon\ge2\) suffices for \(k\le q/2\), and each of the finitely many remaining \(k>1\) gives a limit \(k^\epsilon>1\).
Thus \(c_\epsilon=\prod_{q\ {\rm prime}} \gamma_q>0\).
For \(\epsilon=1\), every \(\gamma_q=1\) since \(q^2\ge4(q-1)\) and \(k(q-k)\ge q-1\) for \(1\le k<q\).

We prove a lower bound \(s^{-\beta}\prod_{q\mid a,\ q\ {\rm prime}}\gamma_q\) by induction on \(a\).
For \(a=1\) the fraction is one by the nonvanishing assumption.
For \(a>1\) choose a prime divisor \(q\).
Write \(a=q^e b\) with \(e\ge1\) and \(q\nmid b\).
Multiplication identifies \(U_{q^e}\times U_b\) with \(U_a\), since the orders are coprime and each component is recovered by powering with exponents equal to one on that component and zero on the other modulo their orders.
Thus we may write each original monomial as a monomial in both coordinates, denoted \(w,y\).
In applications of induction to a product of primitive sets of coprime orders, every monomial in the separate coordinates is a single monomial in the product by the same choice of exponents.

First take \(e=1\).
After collecting exponents modulo \(q\) in the first coordinate, write the sum as
\[
                    \sum_{i=0}^{q-1} w^i f_i(y)
\]
with at most \(s\) terms in all the \(f_i\) together.
Choose \(f_j\) with the least number \(m\) of terms, including empty lists.
Since \(\sum_{i=0}^{q-1}w^i=0\) on \(U_q\), we can replace every \(f_i\) by \(f_i-f_j\).
Let \(k\) be the number of these differences that are nonzero somewhere on \(U_b\).
We have \(1\le k\le q-1\).
The \(k\) differences together use at most
\[
                  s-(q-k)m+km=s+(2k-q)m
\]
terms, since each of the discarded \(q-k\) original lists had at least \(m\) terms.
Let \(u\) be the smallest number of terms in a surviving difference and choose one attaining it.
If \(k\le q/2\) then \(u\le s/k\).
If \(k>q/2\), use \(m\le s/q\) to obtain \(u\le2s/q\).

Apply induction to this difference on \(U_b\).
Wherever it is nonzero, the sum in \(w\) has at most \(k\) nonzero coefficients and at least one, with the coefficient at \(j\) zero.
It cannot vanish on all of \(U_q\), since a polynomial of degree at most \(q-1\) vanishing there is a scalar multiple of \(1+w+\cdots+w^{q-1}\).
The full cyclic estimate also gives at least \(q/k-1\) nonzero values after deleting \(w=1\).
For \(k\le q/2\) the resulting fraction on \(U_q\) is at least
\[
                     \frac{q-k}{k(q-1)}\ge \gamma_q k^{-\beta}.
\]
For \(k>q/2\) it is at least \(1/(q-1)\ge \gamma_q(2/q)^\beta\).
Multiplying the respective bounds by \(u^{-\beta}\prod_{q'\mid b,\ q'\ {\rm prime}}\gamma_{q'}\) proves the induction step.

Now let \(e>1\) and put \(n=q^{e-1}\).
Group the terms as
\[
              \sum_{j=0}^{n-1} w^j F_j(w^n,y).
\]
Here \(w^n\) runs through \(U_q\) with every fiber a full coset of the \(n\)-th roots.
Indeed \(w^n\) of order \(q\) forces \(w\) to have order \(q^e\).
If \(g_0\) of the \(F_j\) survive on \(U_q\times U_b\), one of them uses at most \(s/g_0\) terms.
Use induction at \(qb<a\) for that function.
Wherever it survives, the sum on the fiber has at most \(g_0\) terms with distinct exponents modulo \(n\), at least one nonzero.
The fraction on that fiber is at least \(1/g_0\).
Since \(g_0^{\beta-1}\ge1\) and \(qb\) has the same prime divisors as \(a\), this proves (7) with just one factor \(\gamma_q\) for the entire prime power.

<a id="reduction"></a>
## Detecting the occupied roots of each order

Write \(m_\eta\) for the multiplicity of \(\eta\in\overline{\mathbb F}_p^\times\) in \(\bar P\), with value zero at a nonroot.
Every root is nonzero and \(1\le m_\eta\le d<p\) there.
Factoring \(\bar P\) at each such point gives
\[
 \frac{\bar R}{\bar P}=d-X\frac{\bar P'}{\bar P},\qquad
 \operatorname{Res}_{X=\eta}
       \left(\frac{\bar R}{\bar P}\frac{dX}{X}\right)=-m_\eta.        \tag{8}
\]
Thus all the roots give simple poles, even at repeated factors of \(\bar P\).
For example a lift in (1) always exists by taking \(C=1-X^N\) with \(N\) the least common multiple of the occupied orders.
This \(N\) is prime to \(p\), so \(\bar C\) removes all the nonzero finite poles of \(\bar R/\bar P\) by (8).
The quotient is regular at zero and \(\bar C\bar R/\bar P\) is a polynomial over \(\mathbb F_p\).
Lift its coefficients to integers.

For any \(C\) in (1), the order of vanishing of \(\bar C\) is constant on \(U_a\).
In fact for \(p\nmid b\) the reduction of \(\Phi_b\) has just the simple primitive \(b\)-th roots by the factorization of \(X^b-1\) and induction on divisors.
For \(i\ge1\),
\[
 \Phi_{bp^i}(X)\Phi_b(X^{p^{i-1}})=\Phi_b(X^{p^i}),\qquad
 \overline{\Phi_{bp^i}}=\bar\Phi_b^{p^i-p^{i-1}}.
\]
The first identity follows by separating the preimages of primitive \(b\)-th roots by the \(p\)-part of their orders, and the second by powering in characteristic \(p\).
We use the factorization and integrality in [Bel17, author notes of 12 April 2017, pp. 3, 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).

Fix \(a\) with \(b_a>0\) and denote the common multiplicity in \(\bar C\) by \(k_a\).
By (1) and (8) we have \(k_a\ge1\).
Choose an integer \(j\) so that \(X^j\bar E\) is a polynomial.
At every \(\eta\in U_a\) the order of this polynomial is \(k_a-1\) if \(m_\eta>0\) and at least \(k_a\) otherwise.
Consequently the Hasse derivative
\[
              [V^{k_a-1}]\big((X+V)^j\bar E(X+V)\big)
\]
is nonzero on precisely \(b_a\) points of \(U_a\).
Each monomial of \(X^j\bar E\) contributes at most one term, by the binomial expansion.
Applying (7) proves (2), including when factors cancel in either characteristic.

<a id="residues"></a>
## Residues of shifted fractions

Reduce (5) modulo \(p\), which is possible since every denominator remains a nonzero polynomial.
Take residues after multiplication by \(dX/X\).
For the derivative term the differential is \(d\bar J\), whose Laurent expansion at every nonzero point has zero coefficient of \((X-\eta)^{-1}dX\).
On \(U_a\) a term with \(a\nmid n_j\) is regular.
When \(a\mid n_j\), substitution of \(X=\eta(1+u)\) gives the residue
\[
 \bar c_j\eta^{v_j}
 [u^{-1}]\frac{(1+u)^{v_j-1}}{(1-(1+u)^{n_j})^{l_j}}.
\]
The last coefficient is independent of \(\eta\).
The denominator has a well-defined finite order even if \(p\mid n_j\), since writing \(n_j=p^v n'\) with \(p\nmid n'\) gives \(1-(1+u)^{n_j}=(1-(1+u)^{n'})^{p^v}\).
Hence on each \(U_a\) the function \(\eta\mapsto -m_\eta\) in (8) is represented by at most \(S\) Laurent monomials.
Applying (7) at the occupied orders proves (2) with \(S\).

<a id="support"></a>
## Applying the arithmetic estimate to the same orders

If the uniform gap fails, [C933 v35, (9) and the record reduction](Yin_C_G0933_v35.md#records) supplies shrinking strict records.
The minimum there includes all leading coefficients.
Eventually a minimizer at a strict drop is monic up to sign, irreducible, reciprocal with constant term one and of even degree, and every positive power of each root retains degree \(d\).
The reciprocity input is [Smy71, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), since each root of the monic minimizer is an algebraic unit different from one and \(\exp(\mu)\) eventually lies below the real root greater than one of \(X^3-X-1\).
The [inspection of pp. 169–175](../audits/literature/Smy71/Yin_U001.md#smy71-u001) includes the qualification on the constant endpoint in the coefficient lemma.
The degree argument uses [C231 v1, (17)–(19)](Yin_C_G0231_v1.md#all-positive-power-existence-descent) with the [self-review in R515](../audits/reviews/Yin_R_G0515_v1.md#current-arithmetic-norm-finding) and the direct check of norm descent in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).

Put \(\Delta=\log d-d^{-1}\log|\operatorname{disc}P|\).
By [C933 v233, (1)](Yin_C_G0933_v233.md#statement) for monic irreducible units of sufficiently small positive measure,
\[
                         \Delta\gg \mu^{-1/3}L.
 \tag{9}
\]
We use the bound with the [input limits of R2817](../audits/reviews/Yin_R_G2817_v1.md#finding), including the [monic resultant convention](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) and [Ked07, spring 2007, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one.
The prime estimate was accepted at statement depth with ineffective constants.

Following [C992 v10, (17)](Yin_C_G0992_v10.md#loss), multiplication by \(P'\) on \(\mathbb Z[X]/(P)\) has determinant of modulus \(|\operatorname{disc}P|\), by evaluation at the distinct complex roots.
Over \(\mathbb F_p\) the nullity is \(\deg\gcd(\bar P,\bar P')=d-r\).
Indeed the kernel consists of the multiples of \(\bar P/\gcd(\bar P,\bar P')\) modulo \(\bar P\), and every multiplicity drops by exactly one on differentiation since \(p>d\).
Lift a basis containing a basis of this kernel to integral columns.
The determinant of the change of columns is prime to \(p\), and \(d-r\) image columns are divisible by \(p\).
Thus \(p^{d-r}\mid\operatorname{disc}P\) and
\[
                    \Delta\le\log(d/p)+x\le x.                      \tag{10}
\]

In [C904 v302, (1)](Yin_C_G0904_v302.md#statement) take just this \(p\), multiplicity index and precision both one, and all \(b_a\) distinct roots at each order.
The unit is nontorsion, its powers preserve degree and \(\Delta\) is positive by (9).
The quantities \(W,E\) of that estimate are \(x\) and \((\log p/d)\sum_a b_a^2/\varphi(a)\).
This uses the simultaneous estimate for one choice of layers, independently of the later divided trace and growth applications in that claim.
With \(\beta=1+\epsilon\), (2) gives for every positive integer \(t\)
\[
 \frac{c_\epsilon t x}{s^\beta}
       \le \frac{t\log p}{d}\sum_a\frac{b_a^2}{\varphi(a)}
       \ll x+\Delta+\log t+2t^2\mu .                                  \tag{11}
\]
Take \(t=\lceil\sqrt{x/\mu}\rceil\).
By (9)–(10), \(x\to\infty\), \(t^2\mu=O(x)\) and \(\log t\le\log2+(\log x+L)/2=O(x)\) eventually.
Hence \(s\gg_\epsilon(x/\mu)^{1/(2+2\epsilon)}\).
Using (9)–(10) again proves both support bounds in (4), taking \(\epsilon=1\) for the first.
For each fixed \(\epsilon>0\) the lower limit of \(\log s/L\) is at least \(2/(3(1+\epsilon))\), so letting \(\epsilon\) decrease to zero gives the stated exponent.
The same reasoning applies to \(S\) using (2) for (5).

<a id="height"></a>
## The height of the signed difference

Equation (1) means that every coefficient of \(PE-CR\) is divisible by \(p\).
For each root \(\alpha\) of \(P\),
\[
                       pY(\alpha)=C(\alpha)\alpha P'(\alpha)\ne0.
\]
Indeed irreducibility and \(\mu>0\) exclude torsion roots, and \(P\) is separable with \(P(0)=1\).
Thus \(Y\) is nonzero and \(P\) gives the entire set of nonzero nontorsion poles, all simple.
At every finite prime the coefficient maximum of \(PC\) is one and that of \(Y\) is at most one, including at the dividing prime \(p\).
Now \(m(PC)=\mu\) since \(m(C)=0\), which proves the first equality in (3).

For the comparison at infinity use the [circle calculation of C992 v1, (10)](Yin_C_G0992_v1.md#circle) as in the [application in C992 v10](Yin_C_G0992_v10.md#scope).
With \(B=XP'/P-g\) and \(b_\alpha=\alpha/\max(1,|\alpha|)^2\), the calculation for real reciprocal \(P\) gives
\[
 K(z)=\frac1d\sum_{P(\alpha)=0}
                  \frac{1+\overline{b_\alpha}z}{1-\overline{b_\alpha}z},
 \qquad |B|=g|\Im K|
\]
at regular circle points.
The real part of \(K\) is positive in the disk and nonnegative on the regular boundary.
Thus \(\max(1,|B|/p)\le|1+(g/p)K|\) there.
Since \(K(0)=1\) and \(1+(g/p)K\) has neither zeros nor poles in the open disk, the centered formula for its numerator and denominator gives
\[
                           I(B/p)\le\log(1+g/p).
\]
Using \(d=2g\) we have exactly
\[
                      \frac{Y}{PC}=\frac{E}{pC}-\frac gp+\frac Bp .
\]
Bound the modulus of a sum of three terms by three times their largest modulus and use \(g/p<1/2\).
Solving the same equality for \(E/(pC)\) gives the opposite inequality with the same cost.
This proves the second line of (3).

Apply [C904 v309, (7)](Yin_C_G0904_v309.md#orders) over \(\mathbb Q\) with the single pole class \(P_1=P\) and weight one, as in its [consequence (10)](Yin_C_G0904_v309.md#shortening).
A common sign change handles either leading sign of \(C\).
The full orbit survives, so the estimate gives the last line of (3).
The [scope in R2861](../audits/reviews/Yin_R_G2861_v1.md#finding) separates this argument by simultaneous orders from the bounded length theorem used for (3) of C904 v309.
In particular the latter theorem's external verification assumptions do not enter here.
The [order estimate of C147 v303, (2)](Yin_C_G0147_v303.md#statement) used there retains [Voutier's Theorem and Corollary 2, author manuscript, §1, pp. 1, 3–4](../audits/literature/Vou96/Yin_U001.md#height) at statement scope, without independent verification of the determinant proof or numerical parameters.
Taking logarithms gives \(36H\ge L+3\log(1+H)-O(1)\).
Since \(H\ge\mu>0\), first \(H\ge L/36-O(1)\), then \(36H\ge L+3\log L-O(1)\).
The comparison in (3) proves the last line of (4).

<a id="choice"></a>
## Choosing the prime and the coefficients of the lift

Fix an odd prime \(\ell\ge5\), and set \(u=(\ell-1)/2\).
There are arbitrarily large primes \(p>\ell\) for which \(\mathbb F_p\) contains \(\xi\) of order \(\ell\).
Indeed take \(M\) divisible by all primes up to an arbitrarily large bound at least \(\ell\), and take any prime divisor \(p\) of \(1+M+\cdots+M^{\ell-1}\), with \(M>1\).
Then \(p\) exceeds that bound and \(M\bmod p\) has order \(\ell\), since a value of one would imply \(p\mid\ell\).

For each such prime choose an element \(\xi\) of this order and write
\[
 t_j=\xi^j+\xi^{-j}\in\mathbb F_p,\qquad
 [v]_p\in(-p/2,p/2)\cap\mathbb Z
\]
for the sums and the centered representative of \(v\in\mathbb F_p\).
For all sufficiently large such \(p\) there is an integer \(h\) with
\[
            p/4<h<p/3,\qquad |[ht_j]_p|<p/\ell\quad(1\le j<u).
 \tag{12}
\]
To see this, average the points
\[
       \frac1p(h,h[t_1]_p,\ldots,h[t_{u-1}]_p)
                    \pmod{\mathbb Z^u},\qquad 0\le h<p,
\]
on the real torus.
For each fixed nonzero integer vector \((b_0,\ldots,b_{u-1})\), the average of its exponential character vanishes by a geometric sum unless \(b_0+\sum_{j=1}^{u-1}b_jt_j=0\) in \(\mathbb F_p\).
That equality would give a common root \(\xi\) modulo \(p\) of \(\Phi_\ell\) and
\[
        X^{u-1}\left(b_0+\sum_{j=1}^{u-1} b_j(X^j+X^{-j})\right).
\]
The latter is a nonzero integer polynomial of degree at most \(2u-2<\ell-1\).
It is coprime over \(\mathbb Q\) to \(\Phi_\ell\) by [cyclotomic irreducibility in Bel17, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001), accepted there at statement scope without inspection of an original proof of irreducibility.
Clearing denominators in a polynomial combination equal to one shows that only finitely many primes can give any such common root.

For this fixed \(\ell\), the averages of every trigonometric polynomial therefore tend to its Haar integral.
Use [the qualitative Fejér approximation in Tao10, proof of Proposition 9](../audits/literature/Tao10/Yin_U001.md#fejer-rate) for a continuous nonnegative function supported inside
\[
                    (1/4,1/3)\times(-1/\ell,1/\ell)^{u-1}
                           \pmod{\mathbb Z^u}
\]
with positive integral.
Its average is eventually positive, which proves (12).
Only uniform approximation on a fixed torus is used.
The disputed Lipschitz error estimate in that source is unnecessary, and the threshold for \(p\) may depend on \(\ell\).

<a id="example"></a>
## A squarefree reduction and the signed circle cost

With these choices prescribe
\[
 \bar P=(X^h-\xi)(X^h-\xi^{-1}),\qquad d=2h,\qquad
 C=1-X^{h\ell},\qquad
 E=\sum_{j=0}^{\ell-1}[ht_j]_p X^{hj}.                               \tag{13}
\]
The two factors of \(\bar P\) have disjoint root sets since \(\ell>2\).
Both have simple roots since \(0<h<p\) and all their roots are nonzero.
Thus all \(r=d\) roots give simple poles in (8), and \(p/2<d<2p/3\) by (12).
Writing \(Z=X^h\), differentiation in \(\mathbb F_p(X)\) gives
\[
 \begin{aligned}
 \frac{\bar R}{\bar P}
    &=2h-\frac{hZ}{Z-\xi}-\frac{hZ}{Z-\xi^{-1}}\\
    &=\frac{h}{1-\xi^{-1}Z}+\frac{h}{1-\xi Z}
      =\frac{\sum_{j=0}^{\ell-1}ht_jZ^j}{1-Z^\ell}
      =\frac{\bar E}{\bar C}.
 \end{aligned}
\]
Every coefficient displayed in \(E\) is nonzero modulo \(p\), since \(\xi^{2j}=-1\) is impossible for odd order in odd characteristic.
This gives the two support counts in (6).

An order \(a\) is occupied precisely when \(a/\gcd(a,h)=\ell\), among orders prime to \(p\).
In that case the \(h\)-th powers of primitive \(a\)-th roots run equally often over all primitive \(\ell\)-th roots.
Indeed for a generator \(\zeta\) of order \(a\), the exponent of \((\zeta^h)^j\) relative to \(\zeta^h\) is \(j\bmod\ell\).
Writing \(a=\ell^v b\) with \(\ell\nmid b\), each nonzero class modulo \(\ell\) has \(\ell^{v-1}\varphi(b)\) lifts prime to \(a\) modulo \(a\).
Exactly the two values \(\xi,\xi^{-1}\) give roots of \(\bar P\).
This proves the fraction in (6).

Since \(t_{\ell-j}=t_j\), (12) bounds all coefficients of \(E/p\) in modulus by \(1/\ell\) except possibly those indexed by \(j=0,u,u+1\).
Each exceptional coefficient has modulus at most \(1/2\) by the choice of centered representatives.
Thus \(\sup_{|z|=1}|E(z)/p|\le5/2\).
The circle mean of \(\log|C|\) is zero and \(|C|\le2\), so \(I(1/C)=I(C)\le\log2\).
It follows that \(I(E/(pC))\le\log(5/2)+\log2=\log5\).
For every lift of \(\bar P\) satisfying the finite hypotheses, (3) then gives
\[
              \mu\le T(Y,PC)\le\mu+\log5+\log3+\log(1+g/p).
\]

<a id="lift"></a>
## Irreducible reciprocal polynomials with the prescribed reduction

Choose a monic reciprocal \(P_0\in\mathbb Z[X]\) of degree \(2h\) with reduction (13) and
\[
                P_0(X)\equiv(X-1)^{2h}+2X^h\pmod4 .
\]
Both prescriptions are reciprocal with constant term one, so one may solve the two congruences for each pair of equal coefficients and for the middle coefficient, using \(\gcd(4,p)=1\).
Write \(P_0(X)=X^h Q_0(X+X^{-1})\) with \(Q_0\) monic integral of degree \(h\).
Indeed \(X^i+X^{-i}\) is a polynomial in \(T=X+X^{-1}\) by the recurrence \(D_0=2,\ D_1=T,\ D_{i+1}=TD_i-D_{i-1}\), monic of degree \(i\) for \(i\ge1\).

Take an integral polynomial \(A(T)\) of degree \(h-1\) with positive leading coefficient and \(h-1\) distinct roots in \((-2,2)\), obtained by clearing denominators in a product of distinct rational linear factors.
For positive integers \(N\) let
\[
        Q_N=Q_0-4pN A,\qquad P_N(X)=X^h Q_N(X+X^{-1}).
\]
The added term has exponents between \(1\) and \(2h-1\) and preserves both congruences.
Thus \(P_N(X+1)\) is monic, reduces to \(X^{2h}\) modulo two and has constant term \(2\bmod4\).
The [monic Eisenstein criterion in Con26d, Theorem 4.1, pp. 3–4](../audits/literature/Con26d/Yin_U001.md#con26d-u001) gives irreducibility over \(\mathbb Q\), preserved by translation back.
The cited inspection includes the proof in the monic case.

Fix disjoint closed intervals in \((-2,2)\) around the roots of \(A\), one root in the interior of each and no endpoint a root.
For large \(N\), the term \(-4pNA\) determines the sign of \(Q_N\) at each endpoint.
Since \(A\) changes sign across each of its simple roots, \(Q_N\) has at least one root in each interval.
Choose one from each, giving \(h-1\) distinct real roots.
The remaining root is real since the coefficients are real, and the sum of all roots is \(4pN\operatorname{lc}(A)-[T^{h-1}]Q_0\), which tends to \(+\infty\).
Hence this last root tends to \(+\infty\).
Each root in \((-2,2)\) gives two roots of \(P_N\) on the unit circle.
For large \(N\) the last root gives a positive inverse pair \(\lambda_N,\lambda_N^{-1}\) with \(\lambda_N>1\) and \(\lambda_N\to\infty\).
Consequently \(m(P_N)=\log\lambda_N\to\infty\) with \(p,\ell,h\) fixed.

For every \(j\ge1\), every embedding of \(\mathbb Q(\lambda_N)\) fixing \(\lambda_N^j\) must send \(\lambda_N\) to a root of modulus \(\lambda_N\).
There is only one such root.
In characteristic zero the relative degree counts these embeddings, so \(\mathbb Q(\lambda_N^j)=\mathbb Q(\lambda_N)\).
The same degree equality holds for all conjugates by applying the embeddings to the equality of fields.
This completes the construction in (6).

<a id="limits"></a>
## What the support bounds leave open

By (2) and (6), for the same prescribed reduction every allowed numerator has at least \(\sqrt{(\ell-1)/2}\) terms surviving modulo \(p\), and at least \((c_\epsilon(\ell-1)/2)^{1/(1+\epsilon)}\) for each fixed \(\epsilon>0\).
These lower bounds also apply to \(S\) in (5).
Thus even the minimum support over all cyclotomic denominators can diverge while one particular correction has bounded \(I(E/(pC))\).
The excess \(T(Y,PC)-\mu\) stays bounded in that example and the original measure can grow without bound.

On a subsequence of every hypothetical shrinking strict record sequence, a choice in (1) with \(I(E/(pC))=o(\log(1/\mu))\) would contradict (4) and hence suffice for the unrestricted positive gap.
The support estimates give no such choice.
The example leaves open how small original measure could constrain the sizes and signs of the coefficients on the same integral lift.

## Assessment history

### Decision support-on-primitive-orders

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:35 |
| status | proved |
| reason | I accept (2) through (6) after R3288 and R3289. Subtracting the smallest list costs at most the stated amount for each range of the surviving count. The higher prime powers impose the constant just once. The residue extraction handles repeated roots in the auxiliary denominator and the exact derivative term. The simultaneous layer estimate applies to the actual occupied orders. The constructed lifts have fixed congruences at each prime and may have arbitrarily large measure, so they show the limitation of support without controlling a shrinking sequence. I retain the reported statement-level qualifications on cyclotomic irreducibility, Voutier and the prime estimate, with no effective threshold from the latter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v1](#statement) | Primitive-order support restrictions, height comparison, cost of repeated shifted fractions, record bounds and a family showing the limits of support data. |
| argument | [Primitive roots](#primitive) | Cyclic interpolation, smallest lists and the count through prime powers. |
| argument | [Detection](#reduction) | Common multiplicities and recovery of occupied roots on each primitive order. |
| argument | [Shifted fractions](#residues) | Extraction of the Laurent residue even at inseparable auxiliary factors. |
| argument | [Actual orders](#support) | Record descent, discriminant cost and the simultaneous estimate for one layer. |
| argument | [Circle height](#height) | Retention of the original orbit, normalization and both comparisons. |
| argument | [Prime and coefficients](#choice) | Simultaneous choice of centered residues by a fixed torus test. |
| argument | [Finite reduction](#example) | Squarefree reciprocal polynomial and the coefficient bound. |
| argument | [Integer realizations](#lift) | Irreducibility by translation, real-root separation and power degrees. |
| argument | [Scope](#limits) | Unbounded measure in the boundary test and the need for an upper construction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Joint height convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Minima and full power degree. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization and irreducibility at statement scope. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity for small units. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Inspection scope and endpoint qualification. |
| dependency | [C231 v1](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree descent under powering. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant deficit. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Monic product convention. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Input at modulus one to the deficit estimate. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#loss) | Discriminant calculation on reduction. |
| dependency | [C904 v302](Yin_C_G0904_v302.md#statement) | Simultaneous estimate at the first layer. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#circle) | Integral of the normalized derivative. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#scope) | Earlier comparison for a periodic trace lift. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#orders) | Whole pole class with weight one. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#shortening) | Specialization to the retained orbit. |
| dependency | [C147 v303](Yin_C_G0147_v303.md#statement) | Order selection in the pole estimate. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Voutier input at statement depth. |
| dependency | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative approximation only. |
| dependency | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion. |
| support | [C992 v10](Yin_C_G0992_v10.md#statement) | Earlier period prescription. |
| support | [C883 v17](Yin_C_G0883_v17.md#hasse) | Related coefficient extraction. |
| support | [R515](../audits/reviews/Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm step. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Independent review at the required degree descent. |
| support | [R2817](../audits/reviews/Yin_R_G2817_v1.md#finding) | Limits of the prime input. |
| support | [R2861](../audits/reviews/Yin_R_G2861_v1.md#finding) | Scope of the pole estimate. |
| review | [R3288](../audits/reviews/Yin_R_G3288_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3289](../audits/reviews/Yin_R_G3289_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-support-on-primitive-orders)
