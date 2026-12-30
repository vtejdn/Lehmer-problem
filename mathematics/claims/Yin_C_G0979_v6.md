---
author: Yin
---

# The cost of a rotated difference of two multiples of one strict record

<a id="origin"></a>
## Can the rotation preserve a third line of small measure?

I developed this exploratory argument for Sheng Yin on 30 December 2026 UTC as the research delegate for [the independent multiples in S68](../strategies/Yin_S_G0068.md#next-step) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether two small multiples of one record can supply three distinct lines of small measure after removing their common divisor.
The [rational gap](Yin_C_G0345_v1036.md#statement) and [the gap over the field of roots of unity](Yin_C_G0978_v8.md#statement) would exclude a shrinking sequence if the construction worked throughout it with a surviving nonzero nontorsion root.
The zero case in both gap statements makes this last condition essential.

When \(P Q_1\) and \(uP Q_2\) are independent, division by the common factor \(P\) leaves the pencil of the cofactors.
The [cost of three separately padded rotations](Yin_C_G0979_v3.md#rotations) concerns three prescribed products.
Here only the first two lines are prescribed, and the difference itself must have small measure after normalization.
I rotate the variable in the second multiple and use the inverse rotation to compare two sums of equal average cost.
If the two products of rotations first differ at an index at least a fixed positive fraction of the total degree, the proposed bound forces the average measure of the third line to grow.
The [eighth-root example](#eighth) tests this conclusion with two explicit cyclotomic cofactors and a congruence at two.

<a id="statement"></a>
## A bound in terms of the order of the determinant

Use [total logarithmic Mahler measure in Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength \(\nu\) and natural logarithms, including the leading coefficient.
For \(A(X)=a\prod_j(X-\alpha_j)\ne0\) this gives
\[
 m(A)=\int_{\mathbb T}\log|A(z)|\,d\nu(z)
     =\log|a|+\sum_j\log^+|\alpha_j|,\qquad
 \log^+ x=\log\max(1,x)\quad(x\ge0).
\]
Consider a hypothetical sequence of [strict degree records as in C933 v35](Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) with \(\mu=m(P)\to0^+\).
Thus \(P\) is monic of degree \(d\) and attains the least positive measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
By the argument following (9) there, eventually \(P\) is irreducible and reciprocal of degree \(d=2g\), with \(P(0)=1\).
Every root \(\alpha\) satisfies \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for each \(j\ge1\).
In particular all roots are nonzero and nontorsion and no two distinct roots have quotient a root of unity.

Let \(Q_1,Q_2\in\mathbb Z[X]\) have constant term one and be coprime over \(\mathbb Q\).
Put
\[
 F=P Q_1,\qquad G=P Q_2,\qquad D=\deg F+\deg G,\qquad
 \eta=m(F)+m(G)\longrightarrow0 .
\]
In particular \(\eta\ge2\mu>0\).
For a root of unity \(\xi\) write \(A_\xi(X)=A(\xi X)\).
Take a primitive \(k\)-th root \(\zeta\) with \(k\ge2\) and any root of unity \(u\ne1\).
Assume
\[
 C=\frac{F-uG_\zeta}{1-u}\in\mathcal O_K[X],
 \qquad K=\mathbb Q(\zeta,u),
\]
where \(\mathcal O_K\) is the ring of integers.
All the data may vary.
Write \(\mathbb E_\sigma\) for the uniform mean over all embeddings of \(K\) into \(\mathbb C\), acting on the coefficients together, and set \(\overline m(A)=\mathbb E_\sigma m(A^\sigma)\).

Define
\[
 J=\operatorname{ord}_0(FF_\zeta-GG_\zeta),\qquad
 \operatorname{ord}_0 0=+\infty,\qquad
 \Psi(x)=\frac{x^{1/10}}{(\log x)^3}\quad(x\text{ sufficiently large}).
\]
For \(J<\infty\) we obtain
\[
 \boxed{\quad
 \Psi(\log(1/\eta))\ll
            1+\overline m(C)+\log^+(D/J).
 \quad}                                                               \tag{1}
\]
The implied constant and the threshold for small \(\eta\) are absolute.
The same bound holds with \(C\) replaced by \(C/R\), where \(R=\gcd(F,G_\zeta)\) is normalized by \(R(0)=1\).
In particular \(\delta D\le J<\infty\) for fixed \(\delta>0\) forces \(\overline m(C/R)\to\infty\).
For \(J=\infty\) the reduced generators are \(P,P_\zeta\).

<a id="division"></a>
## Which roots survive in the pencil?

We have \(F-uG_\zeta=(1-u)C\), so the common divisor of the three entries is \(R\).
The polynomials \(P\) and \(P_\zeta\) have disjoint roots by the degree condition on powers.
If every root of \(P\) and of \(P_\zeta\) disappeared in the division, then \(P\mid G_\zeta\) and \(P_\zeta\mid F\) because \(P\) and \(P_\zeta\) have simple roots.
It would follow that \(P_{\zeta^{-1}}\mid Q_2\) and \(P_\zeta\mid Q_1\).
Conjugating the latter divisibility gives \(P_{\zeta^{-1}}\mid Q_1\), contradicting coprimality.
Thus some nontorsion root of the record or its rotation survives.
In particular \(F,G_\zeta\) are nonproportional.
All three scalar coefficients of the relation are nonzero, so the three lines are distinct in the span of \(F,G_\zeta\).
Division by \(R\) preserves the relation and the dimension.

All three constants are one.
By the [normalized factor calculation of C978 v8](Yin_C_G0978_v8.md#scope), \(R\) and all three quotients have algebraic integer coefficients in \(K\) and constant one.
At each embedding \(0\le m(R^\sigma)\le m(F)\), by additivity and the nonnegative measures of the normalized factors.
In particular \(\overline m(C)=\overline m(C/R)+\overline m(R)\) with \(0\le\overline m(R)\le\eta\), which transfers (1) to the quotient.
The joint coefficient field over \(E=\mathbb Q(\mu_\infty)\) has relative degree one.
The [three-line gap of C978 v8](Yin_C_G0978_v8.md#statement) therefore already gives
\[
 \epsilon_1\le
 \max_\sigma\big(m((F/R)^\sigma)+m((G_\zeta/R)^\sigma)+m((C/R)^\sigma)\big)
 \le\eta+\max_\sigma m((C/R)^\sigma).
\]
The argument for (1) below uses the mean and is independent of this gap.

When \(J=\infty\), cancellation of \(PP_\zeta\) gives \(Q_1 Q_{1,\zeta}=Q_2 Q_{2,\zeta}\).
Coprimality yields \(Q_1\mid Q_{2,\zeta}\) and \(Q_2\mid Q_{1,\zeta}\).
The degrees agree and the constants are one, so both divisibilities are equalities.
Thus \(R=Q_1\) and the reduced third entry is \((P-uP_\zeta)/(1-u)\).

<a id="rows"></a>
## Two sums obtained from the same conjugates

Suppose \(J<\infty\), so \(J\ge1\) by the constants.
Put \(H=F-uG_\zeta\) and use the rows
\[
 L=(F,-uG_\zeta,H),\qquad N=(G,-uF_\zeta,G-uF_\zeta).
\]
The first row gives the three lines in the chosen pencil.
The second row may span a different pencil and will enter only the measure estimate.
If \(H^c\) denotes coefficientwise complex conjugation, then
\[
 -u H^c(\zeta X)=G(X)-uF(\zeta X).
\]
Rotation and multiplication by a root of unity preserve the circle mean at every embedding, and conjugation permutes the embeddings.
Consequently the six entries have total averaged cost
\[
 M=\sum_{i=1}^3(\overline m(L_i)+\overline m(N_i))
   =2\eta+2\overline m(H)
   \le 2\eta+2\overline m(C)+2\log 2 .                                \tag{2}
\]
Here \(H=(1-u)C\) and \(|1-\sigma(u)|\le2\).
Both rows have constant vector \((1,-u,1-u)\) with every entry nonzero.
Each third entry is the sum of the first two.
All the two-column minors equal up to sign
\[
 \Delta=L_1N_2-L_2N_1=-u(FF_\zeta-GG_\zeta),
 \qquad \operatorname{ord}_0\Delta=J .
\]

<a id="radial"></a>
## The comparison over the cyclotomic field at a variable radius

Use the [two-row estimates of C917 v20](Yin_C_G0917_v20.md#determinant) over \(K\).
For \(s\ge0\) put \(m_s(A)=m(A(e^{-s}X))\) and
\[
 h_s(A,B)=\int_{\mathbb T}
       \log\max\{|A(e^{-s}z)|,|B(e^{-s}z)|\}\,d\nu(z).
\]
In averaged expressions involving these functions, apply \(\sigma\) to every polynomial inside the mean.
Put
\[
 W(s)=\mathbb E_\sigma\sum_{i<j} h_s(L_i^\sigma N_j^\sigma,L_j^\sigma N_i^\sigma).
\]
The bound in [C917 v20, (5)](Yin_C_G0917_v20.md#determinant) is stated at \(s=1/J\).
We need it for every \(0<s\le1/J\).
We adapt the [variable-radius argument of C917 v25, (19)](Yin_C_G0917_v25.md#targets) for integer rows by keeping the field average in the estimates of C917 v20.

For each pair \(i<j\) the two products have the same nonzero constant and difference \(\pm\Delta\).
All products belong to \(\mathcal O_K[X]\).
Their individual averaged logarithmic means at radius \(e^{-s}\) are nonnegative by [Jensen's formula in Hay59, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) and the nonzero integral norm of each constant.
The three quotients \(L_jN_i/(L_iN_j)\) are those in [C917 v20, (9)](Yin_C_G0917_v20.md#local).
The first alternative in [C917 v20, (10)–(12)](Yin_C_G0917_v20.md#radial) holds with order \(J\), the total product cost is \(2M\), and the area estimate uses \(\kappa=2\).
Thus for sufficiently small absolute \(\rho>0\) and \(0<s\le1/J\),
\[
 W(s)\le 2(1+O(\rho))Z(s/2)
     +C_\rho\left(1+M+\log\frac1{Js}+\log(2+W(s))\right),             \tag{3}
\]
where \(Z(t)\) averages the sum of \(\log(e^{-t}/|\alpha|)\) over the distinct nonzero zeros \(\alpha\) of \(\Delta^\sigma\) inside \(|z|<e^{-t}\).
The implicit constant in \(O(\rho)\) is absolute.

With \(b=[X^J]\Delta\ne0\), the integral norm gives \(\mathbb E_\sigma\log|\sigma b|\ge0\).
Removing \(X^J\) and applying Jensen at depth \(s/2\) bounds \(Z(s/2)\) above by \(\mathbb E_\sigma m_{s/2}(\Delta^\sigma)+Js/2\), counting multiplicities for this upper bound.
Each expression for \(\pm\Delta\) as a difference of two products bounds the last mean by the corresponding pair height plus \(\log2\).
Averaging these three bounds gives
\[
                 Z(s/2)\le W(s/2)/3+\log2+1/2 .
\]
This is [C917 v20, (18)](Yin_C_G0917_v20.md#orders).
Choose \(\rho\) so the coefficient of \(W(s/2)\) in (3) after substitution is less than \(3/4\).
Absorb the logarithm of \(2+W(s)\) with its coefficient into \(W(s)/8+O_\rho(1)\).
For some absolute \(0<\theta<1\) this gives
\[
 W(s)\le\theta W(s/2)+O(1+M+\log(1/(Js))).
\]
Iterate from the specified \(s\).
For each fixed pair of rows the remainder is at most \(\theta^r W(0)\) after \(r\) iterations by radial monotonicity of the means, and \(W(0)<\infty\).
At depth \(s/2^i\) the logarithmic term is \(\log(1/(Js))+i\log2\).
Summing the geometric series and its first moment yields
\[
                   W(s)\ll 1+M+\log(1/(Js)).                        \tag{4}
\]

To recover the two rows, use the [pointwise inequality of C917 v64](Yin_C_G0917_v64.md#separate) at a single embedding and point.
Write \(A_L=\max_i|L_i|\), \(A_N=\max_i|N_i|\) and \(B_{ij}=\max(|L_iN_j|,|L_jN_i|)\).
Each \(B_{ij}\) is at least \(|\Delta|/2\).
Choose an index attaining \(A_L\) and a different index attaining at least \(A_N/2\) in the other row, possible by the sum relation.
Their pair gives \(B_{ij}\ge A_L A_N/2\), so
\[
                  \prod_{i<j} B_{ij}\ge A_L A_N|\Delta|^2/8 .
\]
The mean of \(\log A_N\) is nonnegative since \(N_1(0)=1\).
Jensen and the norm of \(b\) give \(\mathbb E_\sigma m_s(\Delta^\sigma)\ge-Js\).
Taking logarithmic means and using (4) gives
\[
 \mathbb E_\sigma h_s(F,G_{\sigma(\zeta)})
       \le W(s)+2Js+\log8\ll 1+M+\log(1/(Js)).
\]
Here \(|\sigma(u)|=1\) and \(F,G\) have rational coefficients.

For polynomials \(A,B\) of degrees at most \(D\) with \(A\ne0\), the mean \(h_s(A,B)\) equals the integral of \(m_s(A+\lambda B)\) over \(|\lambda|=1\) with probability arclength.
Indeed the mean in \(\lambda\) first gives the logarithm of the maximum by the linear factor formula.
The positive part is bounded on the two circles and the resulting mean is finite by comparison with \(m_s(A)\), justifying the interchange.
An identically zero combination occurs for at most one phase.
For the other phases the root formula bounds the increase from radius \(e^{-s}\) to one by \(Ds\), since each root contributes at most \(s\) to the increase.
This also gives the radial monotonicity used in (4), with the corresponding degrees there.
Take \(s=1/\max(D,J)\), so \(Ds\le1\) and \(\log(1/(Js))=\log^+(D/J)\).
Using (2) now gives
\[
 \mathbb E_\sigma h_0(F,G_{\sigma(\zeta)})
       \ll 1+\eta+\overline m(C)+\log^+(D/J).                         \tag{5}
\]

<a id="rotation"></a>
## Separation of the two boundary logarithms

For a primitive \(k\)-th root \(\xi\) put \(B(\xi)=\|\log|F/G_\xi|\|_{L^1(\nu)}\).
The identity for the maximum of two real logarithms gives
\[
 2h_0(F,G_\xi)=\eta+B(\xi).
\]
For \(k=2\) the integer polynomials \(F,G_{-1}\) both have constant term one, and their quotient has a zero or pole at a nonzero nontorsion point by the [division argument](#division).
Apply [C147 v211, (1)](Yin_C_G0147_v211.md#statement) with these two polynomials, empty cyclotomic products and shift zero.
Writing \(L_0=\log(1/\eta)\), this gives \(B(-1)\gg L_0^{1/4}/(\log L_0)^3\).

Suppose \(k>2\), and set \(q=k/\gcd(k,2)>1\).
Rotation by \(\zeta^2\) changes the multiplicities of the nontorsion roots of at least one polynomial \(T\in\{F,G\}\).
Indeed if both multisets were invariant, both polynomials would contain \(P_{\zeta^2}\), which is coprime to \(P\).
Both cofactors would then be divisible by the same nonconstant polynomial over \(\mathbb C\).
This contradicts their coprimality over \(\mathbb Q\) by the polynomial Bézout identity.
Invariance under a primitive \(q\)-th root is equivalent to invariance under the whole group of \(q\)-th roots.
Passing to reciprocal roots gives the same test for multiplicities of the bases in the factors \(1-\gamma X\).

For every primitive \(k\)-th root \(\xi\) we have
\[
       \|\log|T/T_{\xi^2}|\|_{L^1(\nu)}
                     \le B(\xi)+B(\xi^{-1}).
\]
For \(T=F\), insert \(G_\xi\) between \(F\) and \(F_{\xi^2}\) and change variables by \(\xi^2\) in the second difference.
For \(T=G\), rotate the pair to \(G_{\xi^{-1}},G_\xi\) and insert \(F\).

Under the uniform embeddings of \(K\), \(\sigma(\zeta)\) and \(\sigma(\zeta^2)\) range uniformly over the primitive roots of orders \(k,q\) respectively by [Mil22, Theorem 5.10](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
Indeed \(K=\mathbb Q(\mu_l)\), where \(l\) is the least common multiple of the orders of \(\zeta,u\) and \(\mu_l\) is the group of \(l\)-th roots of unity.
Reduction of the units modulo \(l\) onto the units modulo each divisor is surjective by the Chinese remainder theorem.
Use [C979 v5](Yin_C_G0979_v5.md#statement) with integer quotient \(T/1\) and order \(q\).
The averaged sum \(M_q\) of the two measures after reducing \(T/T_{\sigma(\zeta^2)}\) satisfies \(0<M_q\le 2m(T)\le2\eta\) by the change of nontorsion multiplicities.
Reduction preserves its boundary log ratio.
Thus [C979 v5, (8)](Yin_C_G0979_v5.md#projection) gives
\[
 2\mathbb E_\sigma B(\sigma(\zeta))
   \ge \mathbb E_\sigma\|\log|T/T_{\sigma(\zeta^2)}|\|_{L^1(\nu)}
   \gg \Psi(\log(1/M_q))\gg \Psi(L_0).
\]
Inversion permutes the primitive rotations, giving the factor two on the left.
The last estimate uses eventual monotonicity of \(\Psi\) and \(\Psi(L_0-\log2)/\Psi(L_0)\to1\).
Combining either order case with (5) proves (1).

<a id="eighth"></a>
## An integral difference at an eighth root of unity

Take \(n=d\) if \(g\) is odd and \(n=d+1\) if \(g\) is even.
Set \(h=g+n\), let \(\zeta\) be a primitive eighth root of unity and put \(u=\zeta^{-h}\).
Take the two multiples and their normalized difference to be
\[
 F(X)=P(X)(1-X^n)^2,\qquad
 G(X)=P(X)(1+X^n)^2,\qquad
 C(X)=\frac{F(X)-uG(\zeta X)}{1-u}.                                  \tag{6}
\]
The two cofactors are coprime products of cyclotomic polynomials, so \(m(F)=m(G)=\mu\).
Since \(h\) is odd, \(u\) generates the eighth roots of unity and \(1-u\) divides \(2=1-u^4\).
It also divides each \(1-u\zeta^j\).
Since \(F-G=-4X^nP(X)\), the expression
\[
         [X^j](F-G)+(1-u\zeta^j)[X^j]G
\]
is divisible by \(1-u\) in \(\mathbb Z[\zeta]\) for every \(j\).
This gives integral coefficients of \(C\), constant one and leading coefficient \((1-\zeta^h)/(1-\zeta^{-h})=-\zeta^h\) in degree \(2h\).

Here \(\zeta^n\ne-1\), since \(n\) is twice an odd integer or is itself odd.
The torsion factors in \(F,G_\zeta\) have disjoint roots, and their nontorsion factors \(P,P_\zeta\) are coprime.
Thus \(R=1\) and the three lines represented by \(F,G_\zeta,C\) are distinct, with all the record roots retained in \(F\).
Expanding the product difference in the determinant gives
\[
 FF_\zeta-GG_\zeta
   =-4PP_\zeta X^n(1+\zeta^n)(1+\zeta^n X^{2n}).
\]
In particular \(J=n\), \(D/J=2d/n+4\le6\) and \(\eta=2\mu\).
On any shrinking sequence of records (1) would force \(\overline m(C)\to\infty\), hence also \(\max_\sigma m(C^\sigma)\to\infty\).

<a id="example"></a>
## An exact calculation for the degree-ten polynomial

Take [Lehmer's example, §13, p. 477](../audits/literature/Leh33/readme.md#yin),
\[
             P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1 .
\]
The [degree-ten calculation of C933 v16](Yin_C_G0933_v16.md#arithmetic) supplies the power-degree property used in checking coprimality.
For (6) take \(g=5,\ n=10,\ h=15\), so \(u=\zeta\).
The following finite verification uses only these polynomials and integer arithmetic.
[The check in J223](../computations/programs/Yin_J_G0223/readme.md#result) multiplies the four normalized conjugates directly and computes the root squarings through the even and odd parts.

Reduce \(F(X)-Y G(YX)\) modulo \(Y^4+1\) to \(\sum_{i=0}^3 A_i(X)Y^i\).
For each term \(-[X^j]G\cdot X^j Y^{j+1}\) use \(j+1=4b+i\) and add \(-(-1)^b [X^j]G\cdot X^j\) to \(A_i\), starting with \(A_0=F\) and the other entries zero.
Put
\[
 U=A_0^2-A_2^2+2A_1A_3,\qquad
 V=2A_0A_2-A_1^2+A_3^2,\qquad
 K_0=(U^2+V^2)/2.
\]
Multiplying the evaluations at \(\zeta,-\zeta\) gives \(U+\zeta^2 V\), and the other two give \(U-\zeta^2 V\).
The four denominators have product \(2\) by evaluating \(Y^4+1\) at one.
Thus \(K_0=\prod_\sigma C^\sigma\) is monic integral of degree \(120\), with \(m(K_0)=4\overline m(C)\).

Use the [root squaring identity](../computations/programs/Yin_J_G0171/readme.md#graeffe)
\[
                     K_{r+1}(X^2)=K_r(X)K_r(-X).
\]
Each degree is even, so the polynomials remain monic of degree \(120\) and the root formula gives \(m(K_{r+1})=2m(K_r)\).
For reproducibility, with \(b_{r,j}=[X^j]K_r\) and \(B_r=\max_{0\le j\le120}|b_{r,j}|\), the ten steps use
\[
 b_{r+1,j}=\sum_{v=\max(0,2j-120)}^{\min(120,2j)}
             (-1)^v b_{r,v}b_{r,2j-v}
          \qquad(0\le r<10,\quad 0\le j\le120).
\]
Starting with \(B_0=3932\), the successive integers \(\ell_r\) determined by \(2^{\ell_r-1}\le B_r<2^{\ell_r}\) are
\[
 (\ell_0,\ldots,\ell_{10})
    =(12,20,28,58,105,205,412,794,1561,3116,6220).
\]
The coefficient bound from the elementary symmetric functions and the upper bound by the coefficient sum give
\[
 2^{6219-120}\le B_{10}/2^{120}\le e^{m(K_{10})}
                \le121B_{10}<2^{6227}.
\]
It follows that
\[
             \frac{6099\log 2}{4096}\le\overline m(C)
                          <\frac{6227\log 2}{4096}.
\]
This check concerns only the polynomial displayed here.

<a id="real"></a>
## A real perturbation with denominators at three

Let \(g\ge3\) tend to infinity through odd integers, set \(t=3^{-g}\) and take \(a=3^{-b}\) with \(b\ge2g\) chosen below.
In place of \(P\) in (6) use
\[
 P_{\mathbb R}(X)=(1-X^g)^2-tX^g+a(X^{g-1}+X^{g+1}).
\]
This is monic and reciprocal of degree \(2g\), with constant one and coefficients in \(\mathbb Z[1/3]\).
For \(z=e^{i\theta}\),
\[
 z^{-g}P_{\mathbb R}(z)=2\cos(g\theta)-2-t+2a\cos\theta<0
\]
since \(2a<t\).
There are no circle roots, so reciprocity gives positive measure.
Its modulus on the circle is at most \(2+t+2a-2\cos(g\theta)\).
The logarithmic mean of this upper bound is the logarithm of the larger root of \(Y^2-(2+t+2a)Y+1\), by the root formula and invariance under \(z\mapsto z^g\).
That root tends to one, so \(m(P_{\mathbb R})\to0^+\).

For each fixed \(g,t\) choose \(b\) so the roots are simple and no quotient of distinct roots is torsion.
To see that this is possible write \(A=X^g+X^{-g}-2-t\) and \(B=X+X^{-1}\), so every root \(x\) satisfies \(A(x)+aB(x)=0\) with \(B(x)\ne0\).
A repeated root would annul \(A'B-AB'\), a nonzero Laurent polynomial with leading term \((g-1)X^g\).
There are only finitely many such \(x\), each determining \(a\).
A torsion ratio \(\omega\ne1\) has degree at most \((2g)^2\) since the coefficients are rational and both roots have degree at most \(2g\).
There are only finitely many roots of unity of bounded degree by the integral coefficient bounds on their monic minimal polynomials with all roots on the circle.
If \(\omega^g=1\), zeros of \(A+aB\) at both \(x\) and \(\omega x\) would give \(B(x)=B(\omega x)\), forcing \(x^2=\omega^{-1}\) on the circle.
If \(\omega^g\ne1\), such a zero must satisfy
\[
                 A(x)B(\omega x)-A(\omega x)B(x)=0 .
\]
This Laurent polynomial is nonzero.
Indeed at any root of \(A\), the value of \(x^g\) is one of two positive reciprocal numbers of distinct moduli, so \(A(\omega x)\ne0\) and \(B(x)\ne0\).
Again only finitely many \(a\) are excluded.

The resulting \(F,G_\zeta\) remain coprime by the same root test as in (6).
The division in (6) still takes place in \(\mathbb Z[1/3,\zeta][X]\).
The coefficient of \(X^g\) in \(P_{\mathbb R}\) is \(-2-t\), which fails integrality at three.
Since \(n=2g\) and \(h=3g\), in \(C\) this coefficient is multiplied by \((1-\zeta^{-2g})/(1-u)\), of absolute field norm \(4/2=2\), since \(\zeta^{-2g}\) has order four.
Thus the denominator at three survives in the normalized output too.

For each embedding use its images of \(\zeta,u\).
On the circle \(z^{-h}F(z)\ge0\), since the extra factor after centering is \(2\cos(n\theta)-2\).
Also \(z^{-h}uG(\zeta z)\le0\), since the extra factor is \(2\cos(n(\theta+\arg\zeta))+2\).
Consequently \(|F-uG_\zeta|=|F|+|G_\zeta|\) there.
The arithmetic and geometric mean inequality gives \(m(F-uG_\zeta)\ge\log2+m(P_{\mathbb R})\).
Since \(\mathbb E_\sigma\log|1-\sigma(u)|=(\log2)/4\), we obtain
\[
      m(P_{\mathbb R})+\tfrac34\log2\le\overline m(C)
                      \le\log(8(4+t+2a))-\tfrac14\log2 .
\]
The upper bound uses \(\|P_{\mathbb R}\|_1=4+t+2a\) and coefficient sum four for each cofactor, where \(\|\cdot\|_1\) here sums the absolute coefficients.
Here \(D/J=6\) and \(\eta=2m(P_{\mathbb R})\to0\), while both input logarithms have bounded absolute first moments by their bounded coefficient sums and nonnegative means.
Hence the log ratio in the [rotation lower bound](#rotation) also has bounded absolute first moment.
This is the step that requires integral polynomials in C979 v5.
Divisibility at two alone allows bounded third measure separated from zero even with the stated root and symmetry conditions.

<a id="limits"></a>
## What remains of the proposed supply

The first unsupported step would deduce \(\max_\sigma m((C/R)^\sigma)=o(1)\) from the two small input measures and divisibility of \(F-uG_\zeta\) by \(1-u\).
The congruence in (6) gives integrality, and (1) forces the opposite behavior for its mean on shrinking records.
The [generation criterion of C986 v16](Yin_C_G0986_v16.md#statement) uses polynomial coefficient bounds on a family of multiples.
The [ternary count of C990 v11](Yin_C_G0990_v11.md#statement) applies under its real-root and length hypotheses.
Using either source here would first require a pair with coprime cofactors and \(\eta=o(1)\).

For any new pair satisfying the hypotheses, first compute \(FF_\zeta-GG_\zeta\).
If this polynomial vanishes identically, the question reduces to the two unpadded rotations.
For finite \(J\), even bounded \(\overline m(C/R)\) would require
\[
               \log^+(D/J)\gg\Psi(\log(1/\eta))
\]
eventually along the sequence.
An early enough difference escapes this particular growth estimate.
It supplies no upper bound for the third line, and the fixed positive gap still applies to the maximum over embeddings.
The comparison leaves general arithmetic constructions and the unrestricted Lehmer problem open.

## Assessment history

### Decision rotated-determinant-and-third-cost

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:55 |
| status | proved |
| reason | I adopt (1) through (6), the reduction when the determinant vanishes and the stated examples after R2824. I checked the order and normalization of the two rows, the variable radius within C917 v20 and the use of the primitive rotations to separate the two boundary logarithms. The order of the determinant must be finite for the quantitative estimate. It is the average that diverges in the eighth-root construction on hypothetical shrinking records. J223 verifies only the finite example. A general construction of the required third line is still missing. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C979 v6](#statement) | A quantitative lower bound for the average cost of a rotated difference when the two products first differ at finite order. |
| argument | [Cancellation](#division) | Survival of a nontorsion root and the case of identical products. |
| argument | [Conjugate sums](#rows) | The same averaged cost for both rows and their common determinant. |
| argument | [Radial comparison](#radial) | Local area bound, iteration and recovery of the heights. |
| argument | [Primitive rotations](#rotation) | The two orders of the boundary separation argument. |
| argument | [Eighth roots](#eighth) | Integral difference, coprimality and the order relative to the degree. |
| argument | [One finite example](#example) | Exact conjugate product and coefficient bounds after root squaring. |
| argument | [Rational perturbation](#real) | Upper and lower bounds with an uncancelled denominator at three. |
| argument | [Scope](#limits) | The missing upper estimate and the remaining orders. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation of the record under all positive powers. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#scope) | Integral normalization of the common divisor and the quotients. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | Fixed positive gap over the cyclotomic field after cancellation. |
| dependency | [C917 v20](Yin_C_G0917_v20.md#local) | Area estimate (9) with the two rows. |
| dependency | [C917 v20](Yin_C_G0917_v20.md#radial) | Inequality (12) throughout the required range. |
| dependency | [C917 v20](Yin_C_G0917_v20.md#orders) | Counting zeros of the same determinant. |
| dependency | [C917 v64](Yin_C_G0917_v64.md#separate) | Pointwise product inequality to recover the two heights. |
| dependency | [C147 v211](Yin_C_G0147_v211.md#statement) | Integral boundary separation when the rotation has order two. |
| dependency | [C979 v5](Yin_C_G0979_v5.md#statement) | Rotation order, degree and measure after cancellation. |
| dependency | [C979 v5](Yin_C_G0979_v5.md#projection) | Averaged estimate (8) for the rotation by the square. |
| dependency | [C933 v16](Yin_C_G0933_v16.md#arithmetic) | Power degrees of the degree-ten example. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Measure with probability arclength and leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with a nonzero constant after removing the initial monomial. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Primitive conjugates and their uniform distribution in the larger field. |
| support | [C917 v25](Yin_C_G0917_v25.md#targets) | Earlier iteration for integral rows. |
| support | [Leh33](../audits/literature/Leh33/readme.md#yin) | Source of the degree-ten polynomial. |
| support | [J171](../computations/programs/Yin_J_G0171/readme.md#graeffe) | Root squaring identity and coefficient bound. |
| support | [J223](../computations/programs/Yin_J_G0223/readme.md#result) | Integer verification of the finite calculation, repeated by the reviewer. |
| support | [R2681](../audits/reviews/Yin_R_G2681_v1.md#finding) | Review of the rotating quotient estimate. |
| support | [R2671](../audits/reviews/Yin_R_G2671_v1.md#finding) | Review of the three-line gap at bounded relative degree. |
| review | [R2824](../audits/reviews/Yin_R_G2824_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rotated-determinant-and-third-cost)
