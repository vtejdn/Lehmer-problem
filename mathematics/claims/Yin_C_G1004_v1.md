---
author: Yin
---

# A uniform Mahler gap for reciprocal polynomials satisfying a differential equation of order two

<a id="origin"></a>
## From two summands to an equation for the polynomial

On 30 December 2026 UTC I developed this project deduction for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question arose from the [reciprocal sums in C980 v1](Yin_C_G0980_v1.md#construction).
A summand with few distinct zeros has a logarithmic derivative of bounded degree even when its multiplicities grow.
The [independent test in S71](../strategies/Yin_S_G0071.md#mechanism) asks what follows from the differential equation alone.

The two expansions of the logarithmic derivative give a short recurrence for an initial segment of the integer power sums.
The generating function obtained by continuing that recurrence satisfies the same Riccati equation as the logarithmic derivative.
Reversing the rational solution gives a second one.
Together they recover two summands whose zeros and poles can be determined from the integer power sums.

<a id="statement"></a>
## The gap at fixed coefficient degree

Write \(\theta=z\,d/dz\) and use reversal without conjugation, writing \(R_n F(z)=z^n F(1/z)\) for a polynomial of degree at most \(n\).
For \(F(z)=c\prod_i(z-\alpha_i)\ne0\) use the [total logarithmic Mahler measure of Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
                 m(F)=\log|c|+\sum_i\log\max(1,|\alpha_i|)
\]
with natural logarithms and multiplicities.

For every integer \(h\ge0\) there is a number \(\delta_h>0\) with the following property.
Let \(P\in\mathbb Z[z]\) be monic of degree \(N\) with \(R_NP=\varepsilon P\) for \(\varepsilon\in\{1,-1\}\).
Suppose
\[
             A\theta^2P+B\theta P+CP=0,\qquad A\ne0,                 \tag{1}
\]
where \(A,B,C\in\mathbb C[z]\) have degrees at most \(h\), allowing either of \(B,C\) to vanish.
Then
\[
                 \boxed{\quad m(P)=0\quad\text{or}\quad
                                      m(P)\ge\delta_h.\quad}        \tag{2}
\]
The three coefficients may depend on \(P\), with no restriction on their sizes.
The degree of \(P\), the multiplicities and the number of roots off the circle are unrestricted.

We take \(\delta_h\le\log 2\).
For a monic complex polynomial \(P\) satisfying the same reversal and equation, (2) holds for \(m(cP)\) whenever \(c\ne0\) and \(cP\in\mathbb Z[z]\).
Indeed \(c\) is then a nonzero integer.
For \(|c|\ge2\) the leading coefficient alone suffices, and for \(c=\pm1\) the polynomial \(P\) is integral.

For the [reciprocal sums below](#sums), one can take \(h\) to be six times the number of distinct zeros of the summand with constant term one.

<a id="reduction"></a>
## Removing repeated roots

Suppose there is a sequence as in (1) at fixed \(h\) with \(0<m(P)\to0\).
A bounded degree and bounded measure give only finitely many monic integer polynomials, since the elementary symmetric functions bound the coefficient of \(z^{N-j}\) by \(\binom Nj e^{m(P)}\) in absolute value.
Thus \(N\to\infty\).

All roots are nonzero since \(P(0)=\varepsilon\).
At a root \(\xi\) of multiplicity \(e\ge2\), the three polynomials \(\theta^2P,\theta P,P\) have orders \(e-2,e-1,e\), respectively.
Equation (1) forces \(A(\xi)=0\).
Let \(G\) be the product of \((z-\xi)^e\) over the distinct repeated roots \(\xi\) of multiplicity \(e\), taking \(G=1\) if there are none.
The repeated roots form a union of full conjugacy classes with constant multiplicity on each class.
Both \(G\) and \(P/G\) are integral by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
The root lists of both factors are invariant under inversion, so each satisfies a reversal identity with its own sign.
Every irreducible factor of \(G\) has degree at most \(h\) and measure at most \(m(P)\).
By the same finiteness argument, eventually \(m(G)=0\).
Thus the squarefree factor \(P/G\) still has positive measure tending to zero and degree tending to infinity.

Write \(H=\theta G/G=U/V\), where \(V\) is the monic product on the distinct roots of \(G\).
Logarithmic differentiation gives \(\deg U,\deg V\le h\).
For \(P/G\) the coefficients of the equation are
\[
     V^2 A,\qquad V^2(B+2AH),\qquad
                   V^2\big(C+BH+A(\theta H+H^2)\big).
\]
These are polynomials of degree at most \(3h\), since \(V^2\theta H=V\theta U-U\theta V\).
The leading coefficient of the equation remains nonzero.
From now on \(P,N,\varepsilon,A,B,C\) refer to this squarefree polynomial, its degree and sign, and its new coefficients.
Put \(d=\max(1,3h)\) and \(\mu=m(P)\).

<a id="moments"></a>
## A growing interval of small integer power sums

Set
\[
 T=\frac{\theta P}{P},\qquad
 T(z)=\sum_{j\ge1}t_jz^j,\qquad
 T(z)+T(1/z)=N.                                                       \tag{3}
\]
The series is at zero and the last identity follows by logarithmically differentiating \(R_NP=\varepsilon P\).
Since \(P(0)=\pm1\), the series has integer coefficients.
Writing \(\alpha_1,\ldots,\alpha_N\) for the roots gives
\[
                  t_j=-\sum_i\alpha_i^{-j}=-\sum_i\alpha_i^j
\]
by inversion of the list.
Choose
\[
 M=\left\lfloor\log N\min\{\log N,\mu^{-1/2}\}\right\rfloor,\qquad
 L=1+M+\sum_{j=1}^M|t_j|.
\]
Then \(M/\log N\to\infty\), \(M\le(\log N)^2\) and \(M\mu=o(\log N)\).
We will use
\[
                            L\le N^{1/2+o(1)}.                       \tag{4}
\]

We apply the [reflected distance calculation in C904 v341](Yin_C_G0904_v341.md#arcs) to the entire squarefree list, as in the [integral discriminant argument in C1003 v2](Yin_C_G1003_v2.md#integer).
Here the total radial cost gives the estimate for growing \(j\).
Put \(b_i=\max(1,|\alpha_i|)\), \(w_i=\alpha_i/b_i^2\) and \(\rho=1-1/N\).
For distinct indices,
\[
 |1-\rho w_i\overline{w_j}|
 \ge\sqrt\rho\,|1-w_i\overline{w_j}|
 \ge\sqrt\rho\,\frac{|\alpha_i-\alpha_j|}{b_i b_j}.
\]
The first inequality follows by squaring and using \(|w_i\overline{w_j}|\le1\).
In the second, roots on opposite sides give equality and roots on the same side give \(|\alpha_i-\alpha_j|/(b_i b_j)=|w_i-w_j|\).
In the latter case the difference of the squared moduli is \((1-|w_i|^2)(1-|w_j|^2)\).

Sum the negative logarithms over ordered pairs, bounding each diagonal term by \(\log N\).
The product of \(|\alpha_i-\alpha_j|\) over the off-diagonal pairs is the absolute value of the nonzero integer discriminant.
Using \(\sum_i\log b_i=\mu\) and expanding the absolutely convergent logarithm series gives
\[
 \sum_{j\ge1}\frac{\rho^j}{j}\left|\sum_i w_i^j\right|^2
 \le N\log N-\frac{N(N-1)}2\log\rho+2(N-1)\mu
 =O(N\log N).
\]
Only exterior roots change under reflection.
For such a root, with \(u_i=\log|\alpha_i|>0\), the change of its \(j\)-th power has modulus \(e^{ju_i}-e^{-ju_i}\le2ju_i e^{j\mu}\).
It follows that
\[
              |t_j|\le O\big(\sqrt{jN\log N}\,\rho^{-j/2}\big)
                                +2j\mu e^{j\mu}.
\]
Summation through \(M\) proves (4).

<a id="bounds"></a>
## Comparing the equation at zero and at infinity

Use the sum of absolute coefficients as the polynomial norm \(\|\cdot\|\) and scale the three coefficients by a common scalar so that \(\|A\|=1\).
Dividing (1) by \(P\) gives the Riccati equation
\[
                       A(\theta T+T^2)+BT+C=0.                       \tag{5}
\]
For series at zero use \(\|\cdot\|_M\), the sum of absolute coefficients in degrees zero through \(M\).
This norm on truncated series is submultiplicative.
We have \(\|T\|_M\le L\) and \(\|\theta T\|_M\le ML\le L^2\).
Since \(M\ge d\) eventually, (5) at zero gives
\[
                        \|C\|\le 2L^2+\|B\|L .
\]
At infinity write \(T=N-\sum_{j\ge1}t_jz^{-j}\) by (3).
In the nonnegative powers of (5), the terms involving the sum use only \(j\le d\), since the coefficient polynomials have degree at most \(d\).
The resulting bound is
\[
             \|N^2 A+NB+C\|\le (2N+\|B\|)L+2L^2 .
\]
Writing \(D=B+NA\) and using \(\|B\|\le N+\|D\|\) gives
\[
      (N-2L)\|D\|\le4NL+4L^2,\qquad
                   \|D\|=O(L),\qquad \|C\|=O(NL).                  \tag{6}
\]
The last two bounds use \(L=o(N)\).

Rearrange (5) as
\[
          AT=\frac CN+\frac{DT+A(\theta T+T^2)}N .
\]
Thus \(\|AT-C/N\|_M=O(L^2/N)\).
Multiplying the rearrangement by \(A\) gives
\[
            A^2T=\frac{AC}N+\frac D N(AT)+
                          \frac{A^2}N\theta T+\frac{(AT)^2}N .
\]
Replacing \(AT\) by \(C/N\) in the linear and quadratic terms on the right costs \(O(L^3/N^2)\) in the truncated norm by (6).
The derivative term costs at most \(ML/N\).
Consequently
\[
 \left\|A^2T-\left(\frac{AC}N+\frac{DC}{N^2}+
                                      \frac{C^2}{N^3}\right)\right\|_M
        \le O(L^3/N^2+ML/N)\le N^{-1/2+o(1)}.                       \tag{7}
\]
The polynomial in parentheses has degree at most \(2d\).
These estimates allow \(A(0)=0\) and arbitrarily small nonzero coefficients of \(A\).

<a id="rank"></a>
## Vanishing of integer minors

Put \(b=2d\), \(r=2b\), and \(A^2=\sum_{a=0}^b g_a z^a\), padding with zeros.
Consider the integer matrix
\[
             \mathcal H=(t_{i+j})_{1\le i\le M-r,\ 0\le j\le r}.
\]
For \(b\le k\le r\) take the column combination given by the vector
\[
                      v_k=\sum_{a=0}^b g_a e_{k-a},
\]
where \(e_0,\ldots,e_r\) are the coordinate vectors.
Its entry in row \(i\) is \([z^{i+k}]A^2T\).
Since \(b<i+k\le M\), (7) bounds this entry by \(N^{-1/2+o(1)}\).

The \(b+1\) vectors \(v_k\) are linearly independent.
Identifying \(e_j\) with \(z^j\) gives the consecutive shifts of the same nonzero polynomial \(z^b A(1/z)^2\).
They can be completed by \(b\) coordinate vectors to a matrix with determinant of absolute value at least a constant depending only on \(d\).
Indeed the maximum of the absolute determinants over the finitely many completions is continuous and positive on the compact set \(\|A\|=1\), \(\deg A\le d\).

Multiply any square submatrix on \(r+1\) rows and all columns by this change of columns.
Expanding the determinant, then dividing by the determinant of the change, bounds the original minor in absolute value by
\[
             O_d(1)L^b\big(N^{-1/2+o(1)}\big)^{b+1}
                             \le N^{-1/2+o(1)}.
\]
Every such minor is eventually zero by integrality, uniformly in the chosen rows.

<a id="series"></a>
## A rational solution from the initial coefficients

Take a nonzero rational kernel vector \((c_0,\ldots,c_r)\) for \(\mathcal H\) and let \(u\) be its largest nonzero index.
For \(E(z)=\sum_{j=0}^u c_jz^{u-j}\) we have \(E(0)\ne0\) and
\[
              [z^{u+i}]ET=\sum_{j=0}^u c_jt_{i+j}=0
                                      \qquad(1\le i\le M-r).
\]
Let \(R\) be the Taylor polynomial of \(ET\) through degree \(u\), divided by \(E\).
This includes the zero function when \(u=0\).
Then \(R\in\mathbb Q(z)\), \(R(0)=0\), and
\[
                       R-T=O(z^{M-r+1})\quad\text{at zero}.          \tag{8}
\]
Write \(R=F/J\) in lowest terms with \(J(0)=1\) and \(\deg F,\deg J\le r\), taking \(J=1\) when \(R=0\).

The operator \(\theta\) preserves a lower bound on the order of vanishing of a series at zero.
By (5) and (8) the polynomial
\[
          J^2\big(A(\theta R+R^2)+BR+C\big)
\]
vanishes through degree \(M-r\).
Its degree is at most \(d+2r\) since \(J^2\theta R=J\theta F-F\theta J\).
Thus \(R\) solves (5) exactly for all sufficiently large \(N\).
The agreement in (8) must eventually break down at a later coefficient.
The rational function \(T\) has \(N\) distinct simple poles at the nonzero roots of \(P\).
The bound of \(r\) on the number of finite poles of \(R\) thus gives \(T\ne R\) for \(N>r\).
The argument below uses both solutions.

<a id="poles"></a>
## Integrality and location of the reciprocal poles

We show that eventually \(J\) belongs to a fixed finite set of polynomials whose roots are roots of unity.
The case \(J=1\) is included.
Suppose \(s=\deg J>0\), and write
\[
 J=1+j_1z+\cdots+j_s z^s,\qquad
                  y_i=[z^{r+1+i}]R\quad(i\ge0).
\]
The generating function of the \(y_i\) has reduced denominator \(J\) and numerator of degree less than \(s\).
Indeed subtract the Taylor polynomial of \(R\) through degree \(r\) and divide by \(z^{r+1}\).
The numerator before division is coprime to \(J\), has degree at most \(r+s\) and vanishes to order at least \(r+1\) at zero.
It follows that
\[
              y_{i+s}+j_1y_{i+s-1}+\cdots+j_s y_i=0
                                                 \quad(i\ge0).      \tag{9}
\]
No nonzero recurrence of smaller order holds from \(i=0\), since its reversed coefficient polynomial would clear the reduced denominator.

Let \(H_a=(y_{a+i+j})_{0\le i,j<s}\).
Then \(H_0\) is invertible.
A nonzero kernel vector would give a linear combination of \(y_i,\ldots,y_{i+s-1}\) vanishing for the first \(s\) indices \(i\).
The combination also satisfies (9), so it would vanish for every \(i\), giving a smaller recurrence.
Let \(K\) send the successive coordinate vectors to the next one and the last to the column \((-j_s,\ldots,-j_1)^{\mathsf T}\).
By (9) we have
\[
              H_a=H_0 K^a,\qquad
                   \chi_K(X)=X^s J(1/X).
\]
The first coordinate vector and its first \(s-1\) iterates form a basis, and the last column gives the relation with coefficient polynomial \(X^s J(1/X)\).
Equivalently, expanding \(\det(XI-K)\) in the last column gives \(X^s+j_1X^{s-1}+\cdots+j_s\).

Take \(m_0=\lfloor M/2\rfloor\).
Since \(r+1+m_0+2s-2\le M-r\) eventually, (8) gives integer entries bounded in absolute value by \(L\) for both \(H_0\) and \(H_{m_0}\).
Write \(\Delta=\det H_0\).
For the eigenvalues \(\xi_1,\ldots,\xi_s\) of \(K\) with multiplicity,
\[
 \begin{split}
   1\le|\Delta|&\le s! L^s,\\
   \det(XH_0-H_{m_0})&=\Delta\prod_{i=1}^s(X-\xi_i^{m_0})
                                             \in\mathbb Z[X].
 \end{split}                                                         \tag{10}
\]

Let \(a>0\) be the least integer for which \(g=a\chi_K\) has integer coefficients.
Since \(\chi_K\) is monic, \(g\) is primitive.
The [power polynomial calculation in C345 v359](Yin_C_G0345_v359.md#powers) gives a related use of primitivity.
We give a determinant argument here allowing coincidences among the powered roots.
For every positive integer \(l\), the polynomial
\[
                        a^l\prod_i(X-\xi_i^l)
\]
is primitive integral.
To see this, take the determinant of multiplication by \(g(t)\) on the free \(\mathbb Z[X]\)-module \(\mathbb Z[X,t]/(t^l-X)\) with basis \(1,t,\ldots,t^{l-1}\).
Over a splitting field of \(t^l-X\) over \(\mathbb Q(X)\) the determinant is the product of \(g(t)\) over its \(l\) distinct roots, giving the displayed polynomial up to sign.
Modulo every prime the quotient ring is a polynomial ring in \(t\) over the prime field by substitution \(X=t^l\).
The reduction of \(g(t)\) is nonzero by primitivity.
Multiplication remains injective in this domain and after passing to the fraction field of the coefficient ring in \(X\).
The determinant is therefore nonzero modulo every prime.

The polynomial in (10) is the primitive polynomial for \(l=m_0\) multiplied by \(\Delta/a^{m_0}\).
Its integral coefficients force \(a^{m_0}\mid\Delta\).
Since \(m_0/\log N\to\infty\) and \(\log|\Delta|=O_d(\log N)\), eventually \(a=1\).
Thus \(\chi_K\) is monic integral.
Also \(K^{m_0}=H_0^{-1}H_{m_0}\) has entries bounded by \(s! L^s\) by the cofactor formula and \(|\Delta|\ge1\).
Using the maximum row sum gives
\[
              \max_i|\xi_i|\le (s\,s! L^s)^{1/m_0}=1+o(1).
\]
The monic integer characteristic polynomials have bounded degree and bounded roots, so they belong to a finite set.
Eventually all their roots have modulus at most one.
The nonzero constant coefficient \(j_s\) forces every modulus to be one.

For the [Kronecker conclusion recorded in Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), the argument here is elementary.
The polynomials on the lists \((\xi_i^l)_i\) are monic integral by the determinant calculation with \(a=1\) and belong to a finite set by the same coefficient bounds.
Each \(\xi_i\) therefore has only finitely many powers and is a root of unity.
This proves the assertion about \(J\), whose roots are their inverses.

<a id="reverse"></a>
## Reversing the rational solution

For a rational function \(Y\) put \(Y^\iota(z)=Y(1/z)\).
We have \(\theta(Y^\iota)=-(\theta Y)^\iota\).
If \(Y\) satisfies (5) in place of \(T\), then \(Z=N-Y^\iota\) satisfies
\[
  \widehat A(\theta Z+Z^2)
      +(-2N\widehat A-\widehat B)Z
      +N^2\widehat A+N\widehat B+\widehat C=0,                       \tag{11}
\]
where \(\widehat A=R_d A,\ \widehat B=R_d B,\ \widehat C=R_d C\).
Indeed \(\theta Z=(\theta Y)^\iota\), and multiplying the inverted equation by \(z^d\) clears the coefficient denominators.
Using the same \(d\) in all three reversals allows their actual degrees to differ.

By (3), \(T\) solves both (5) and (11).
Multiply (5) by \(\widehat A\) and (11) by \(A\), then subtract at \(Z=T\).
The result has the form \(B_1 T+C_1=0\) with both polynomial degrees at most \(2d\).
Each of the \(N\) poles of \(T\) must be a zero of \(B_1\).
Thus \(B_1=0\) for \(N>2d\), and then \(C_1=0\).
Since \(A\widehat A\ne0\), the equations agree after division by their respective leading coefficients in \(\mathbb C(z)\).
In particular
\[
                              S=N-R^\iota
\]
is another rational solution of (5).

The reduced numerator and denominator of \(S\) have degrees at most \(r\), as seen by writing \(S=(N R_r J-R_r F)/(R_r J)\).
Hence \(S\ne T\) for large \(N\).
To distinguish \(R\) from \(S\), use \(F=JR\) and (8) through degree \(r\).
Since \(J\) belongs to a fixed finite set, \(\|F\|=O_d(L)\).
None of the possible denominators vanishes at \(2\) or \(1/2\).
Consequently
\[
                    |R(2)|+|R(1/2)|=O_d(L)=o(N).
\]
The identity \(R=S\) would give \(R(2)+R(1/2)=N\).
Thus \(T,R,S\) are pairwise distinct.

<a id="recovery"></a>
## Recovering the polynomial and the powers of the variable

For any two distinct solutions \(Y_1,Y_2\) among these three, subtraction in (5) gives
\[
         \frac{\theta(Y_1-Y_2)}{Y_1-Y_2}
                        =-Y_1-Y_2-\frac BA .
\]
Define nonzero rational functions over \(\mathbb Q\) by
\[
             U=P\,\frac{T-S}{R-S},\qquad V=P\,\frac{R-T}{R-S}.
\]
They satisfy \(U+V=P\) and
\[
       \frac{\theta U}{U}
          =T+\left(-T-S-\frac BA\right)
                    -\left(-R-S-\frac BA\right)=R.                 \tag{12}
\]
Moreover \(T^\iota=N-T,\ R^\iota=N-S,\ S^\iota=N-R\), so
\[
           \varepsilon z^N U^\iota
          =P\,\frac{(N-T)-(N-R)}{(N-S)-(N-R)}=V.                   \tag{13}
\]

At zero the value of the logarithmic derivative \(\theta U/U\) is the order of \(U\), including a negative order for a pole.
Indeed \(U=z^e U_0\) with \(U_0\) regular and nonzero there gives \(\theta U/U=e+\theta U_0/U_0\).
By (12) and \(R(0)=0\), \(e=0\).
At any finite nonzero point \(\zeta\) of order \(e_\zeta\ne0\) for \(U\), the term \(e_\zeta z/(z-\zeta)\) gives a genuine pole of \(R\).
By the [pole calculation](#poles) every such \(\zeta\) is a root of unity.

Let \(w=\sum_{\zeta\ne0} e_\zeta\), summing over finite zeros and poles with signed orders.
It is the degree of the numerator of \(U\) minus the degree of its denominator in lowest terms.
Since \(U\) has rational coefficients, conjugate roots of unity have the same order, and conjugation here is inversion.
Thus \(z^w U^\iota/U\) has no zero or pole at any finite nonzero point.
At zero the factor \(z^w\) cancels the order \(-w\) of \(U^\iota\), and \(U(0)\ne0\).
The quotient is constant, and applying inversion twice shows that the constant is some \(\sigma\in\{1,-1\}\).
Equations (12) and (13) therefore give
\[
              U^\iota=\sigma z^{-w}U,\qquad
                  P=U\big(1+\varepsilon\sigma z^{N-w}\big).         \tag{14}
\]
A negative exponent \(N-w\) would give a pole of \(P\) at zero.
If \(N-w=0\), then either \(P=0\) or \(P=2U\), the latter forcing \(T=R\).
Hence \(N-w>0\).
All finite zeros of the product in (14) are roots of unity, including after any cancellations of poles.
This contradicts \(m(P)>0\) and proves (2).

If an input is given with an additional factor \(z^a\), \(a\ge0\), its removal preserves the measure.
For an equation (1) on \(z^aP\), division by \(z^a\) replaces \(\theta\) by \(\theta+a\) acting on \(P\), giving coefficients \(A,B+2aA,C+aB+a^2A\) of the same degree bound.
The reversal hypothesis in (2) applies to the factor with nonzero constant term.

<a id="sums"></a>
## Reciprocal sums with a bounded number of distinct zeros in one summand

Let \(Q\in\mathbb C[z]\) satisfy \(Q(0)=1\) and \(\deg Q<N\).
Suppose \(Q\) has at most \(s\) distinct zeros for some integer \(s\ge0\), with arbitrary multiplicities.
For either sign \(\varepsilon\), put
\[
                    P=Q+\varepsilon R_N Q .
\]
For \(\varepsilon=1\) this is monic, and for \(\varepsilon=-1\) its leading coefficient is \(-1\).
In both cases \(R_NP=\varepsilon P\).
If \(P\in\mathbb Z[z]\), then
\[
                  m(P)=0\qquad\text{or}\qquad m(P)\ge\delta_{6s}.  \tag{15}
\]

To prove this, put \(Y=\theta Q/Q\) and \(Z=N-Y^\iota\), the logarithmic derivative of \(R_NQ\) with respect to \(\theta\).
They are distinct because \(Y(0)=0\) and \(Z(0)=N-\deg Q>0\).
The expression for \(Y\) as a sum of multiplicities times \(z/(z-\zeta)\) gives numerator and denominator degrees at most \(s\).
The same degree bound holds for \(Z\) by reversing with length \(s\).
Take the product \(D\) of the two denominators and write \(Y=I/D,\ Z=J/D\).
Then \(D,I,J\) have degrees at most \(2s\) and \(H=I-J\ne0\).
Define
\[
      b_0=-Y-Z-\frac{\theta H}{H}+\frac{\theta D}{D},\qquad
      c_0=-\theta Y-Y^2-b_0Y .
\]
Both \(Y\) and \(Z\) solve \(\theta X+X^2+b_0X+c_0=0\).
For \(Y\) this follows by definition, and the difference of the two left sides vanishes since \(\theta(Y-Z)/(Y-Z)=\theta H/H-\theta D/D\).
It follows by logarithmic differentiation that \(Q\) and \(R_NQ\) both solve the linear equation with operator \(\theta^2+b_0\theta+c_0\).
So does their signed sum.
Multiplication by \(D^2H\) gives polynomial coefficients of degree at most \(6s\).
Indeed \(DH b_0=-(I+J)H-D\theta H+H\theta D\) has degree at most \(4s\), and
\[
              D^2H c_0=-H(D\theta I-I\theta D+I^2)-I(DH b_0).
\]
The coefficient of \(\theta^2\) is nonzero.
Apply (2) to the monic polynomial \(\varepsilon P\).
This also covers \(Q=1\), when the two logarithmic derivatives are \(0,N\).

<a id="stable"></a>
## The stable factor and the coupling parameter

In [C980 v1, (1)–(2)](Yin_C_G0980_v1.md#construction), let \(A_0\in\mathbb R[z]\) have degree \(D_0\), \(A_0(0)=1\) and no zeros in the closed unit disk.
Let \(k,\ell\ge1\) be integers and \(\lambda>1\).
Take
\[
 \begin{split}
 Q&=(1-\lambda z^k)A_0,\qquad N=D_0+k+\ell,\\
 P&=Q+R_N Q=(1-\lambda z^k)A_0+
                       (z^k-\lambda)z^\ell R_{D_0}A_0 .
 \end{split}
\]
The \(k\) distinct roots of the first factor of \(Q\) lie in the open disk, so the number of distinct roots of \(Q\) is \(k\) plus the number of distinct roots of \(A_0\).
Assume this sum is at most \(s\) and \(P\) is integral.
Since \(A_0(1)>0\), the inequality \(P(1)=2(1-\lambda)A_0(1)<0\) gives a real root above one.
The estimate for the entire polynomial in [C980 v1, (2)](Yin_C_G0980_v1.md#construction) applies with \(\tau=\operatorname{arcosh}\lambda>0\).
Together with (15) it gives
\[
                  0<\delta_{6s}\le m(P)\le\operatorname{arcosh}\lambda,
                 \qquad \lambda\ge\cosh\delta_{6s}.
\]
There is no bound on \(\ell\) or on the multiplicities in \(A_0\).
The conclusion about \(\lambda\) requires integrality of \(P\) itself.
Clearing a denominator by a nonunit integer adds the logarithm of its absolute value to the measure.

<a id="limits"></a>
## Scope of the obstruction

The equation applies to the whole polynomial in (1).
The gap transfers to a factor carrying its full measure if the discarded factors have measure zero.
The bound gives no such transfer when the discarded factors can carry positive measure.

The [finite free addition result in C1003 v5](Yin_C_G1003_v5.md#statement) is a separate comparison for monic integral real-rooted inputs of the same degree, each with at least two distinct roots.
A scalar input \((X-a)^n\) translates the roots of the other input by \(a\), with \(X^n\) returning that input unchanged.
The proof of (2) uses no finite free representation.

For a fixed \(h\) the determinant argument uses a fixed number of columns and the pole argument uses a fixed bound on the degree of the recurrence.
The proof supplies no uniform estimate as \(h\) grows.
In particular the application to stable factors leaves open growing \(k\) or a growing number of distinct zeros of \(A_0\).
The [remaining question in S71](../strategies/Yin_S_G0071.md#extent) is whether a hypothetical sequence of shrinking records must admit an equation of usable complexity or a substitute giving the needed constraints on its integer power sums.

## Assessment history

### Decision order-two-gap

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:54 |
| status | proved |
| reason | I adopt (1)–(15) and the stated coupling restriction after R2970. I checked the removal of repeated factors, the shifted integer minors, the powered recurrence determinant, both solutions after reversal and the calculation of the order at zero in the recovered pair. The bound for reciprocal sums uses the number of distinct zeros in a summand, with no bound on their multiplicities. Uniformity here requires fixed coefficient degree in the equation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v1](#statement) | A positive gap for each fixed coefficient degree in the order two equation, including the reciprocal sums with boundedly many distinct roots in a summand. |
| argument | [Repeated factors](#reduction) | Reduction to squarefree polynomials with bounded coefficient degrees in the equation. |
| argument | [Traces](#moments) | Integral coefficients and the reflected discriminant estimate. |
| argument | [Two expansions](#bounds) | Comparison and approximation through the first terms. |
| argument | [Integer minors](#rank) | Vanishing from the shifted columns. |
| argument | [Rational solution](#series) | Riccati equation after recurrence continuation. |
| argument | [Poles](#poles) | Primitive powered polynomial and the locations of the poles. |
| argument | [Reversal](#reverse) | Second solution and noncoincidence. |
| argument | [Two summands](#recovery) | Logarithmic derivatives and the orders of the recovered functions. |
| argument | [Reciprocal sums](#sums) | Construction of a differential equation. |
| argument | [Stable input](#stable) | Restriction of the coupling parameter. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and content. |
| dependency | [C904 v341](Yin_C_G0904_v341.md#arcs) | Reflected distances. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#integer) | Integral discriminant comparison. |
| dependency | [C345 v359](Yin_C_G0345_v359.md#powers) | Powered polynomial convention. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit-circle criterion. |
| dependency | [C980 v1](Yin_C_G0980_v1.md#construction) | Coupling and upper bound in the application. |
| support | [C1003 v5](Yin_C_G1003_v5.md#statement) | Separate finite free comparison. |
| review | [R2970](../audits/reviews/Yin_R_G2970_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-order-two-gap)
