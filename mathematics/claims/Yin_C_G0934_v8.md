---
author: Yin
---

# The last derivative with an exterior root and its arithmetic denominator

Differentiate a monic polynomial until all roots first lie in the closed unit disk.
At the preceding step the normalized derivative has logarithmic Mahler measure zero.
The rest of the polynomial must exceed that derivative in modulus somewhere on the unit circle, but the mean logarithmic excess is at most the original logarithmic measure.
For integer inputs the exact cost of making this comparison integral determines whether the uniform gap for domination applies at a fixed height.

<a id="statement"></a>
## The stopping degree and the comparison

Use natural logarithms, probability arclength \(\nu\) on \(\mathbb T\), and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m(F)=\int_{\mathbb T}\log|F|\,d\nu
     =\log|a|+\sum_i\log^+|\alpha_i|,
 \qquad F(z)=a\prod_i(z-\alpha_i)\ne0.
\]
Roots count with multiplicity, \(\log^+0=0\), and a root is exterior if its modulus exceeds one.
For nonzero polynomials extend the [pair height and excess of C934 v4](Yin_C_G0934_v4.md#comparison) to complex coefficients by the same formulas
\[
 h(U,V)=\int_{\mathbb T}\log\max(|U|,|V|)\,d\nu,\qquad
 E(U,V)=h(U,V)-m(V)=\int_{\mathbb T}\log^+|U/V|\,d\nu .
\]
The integrals ignore the finite zero sets.
The uniform comparison will be used only for integer pairs.

**Theorem.**
Let \(H\) be monic of degree \(N\ge1\) over \(\mathbb C\), with \(\mu=m(H)>0\).
For \(0\le j\le N\) set
\[
 R_j=\frac{j!}{N!}H^{(N-j)},\qquad
 n=\min\{j:m(R_j)>0\},\qquad k=N-n.
\]
Thus \(R_N=H\), \(R_0=1\) and \(R_{j-1}=R_j'/j\) for \(j\ge1\).
Put
\[
 R=R_n,\qquad A=R'/n,\qquad B=R-zA,\qquad
 G=\gcd(A,B),\qquad A_0=A/G,\quad B_0=B/G
\]
with monic gcd.
Then \(1\le n\le N\), both \(A,B\) are nonzero, and \(m(G)=m(A)=m(A_0)=0\).
The excess \(\delta=E(B,A)\) satisfies
\[
 \boxed{\quad 0<\delta=E(B_0,A_0)
       =h(B,A)=h(B_0,A_0)\le m(R)\le\mu .\quad}                    \tag{1}
\]
Every exterior root of \(R\) is simple.
If \(H\) is real and \(H(z)=\pm z^NH(1/z)\), then \(n<N\).

For \(H\in\mathbb Z[z]\) let \(q\) be the least positive integer for which both \(qA_0,qB_0\) have integer coefficients.
Then
\[
 \boxed{\quad h(qB_0,qA_0)=\log q+\delta,\qquad
                   E(qB_0,qA_0)=\delta .\quad}                       \tag{2}
\]
This is the minimum pair height of an integer Laurent presentation of \(B/A\).
For any real \(M>0\) and integer \(Q\ge1\), if \(\mu\le M\) and \(q\le Q\), then
\[
                     \mu\ge\eta(\log Q+M)>0,                         \tag{3}
\]
where \(\eta\) is any threshold in [C934 v4, (5)](Yin_C_G0934_v4.md#comparison).
The [denominator formula](#denominator) and [prime tests](#primes) below are exact.
For a reciprocal input with cyclotomic padding, the [transfer to arbitrary integer polynomials](#criterion) is conditional on a uniform arithmetic bound.

<a id="proof"></a>
## Why the excess is positive and small

Each \(R_j\) is monic of degree \(j\).
Use [Mahler's normalized derivative inequality](../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) at every positive degree to obtain \(0\le m(R_{j-1})\le m(R_j)\).
Thus \(n\) exists and \(R\) is the last polynomial with an exterior root in the descending sequence.
All roots of \(A=R_{n-1}\) lie in the closed disk, including the vacuous case \(A=1\).
Consequently an exterior root of \(R\) cannot be repeated.
If \(B=0\), then \(R=zA\) has no exterior root.
The monic factors \(G,A_0\) of \(A\) both have measure zero.
In particular \(h(B,A)=m(G)+h(B_0,A_0)=h(B_0,A_0)\), and subtracting the respective denominator measures gives the same excess.

Suppose \(\delta=0\).
Continuity then gives \(|B_0|\le |A_0|\) everywhere on \(\mathbb T\), since a strict violation would persist on an arc away from the finite denominator zero set.
Coprimality excludes any circle zero of \(A_0\).
For \(0\le t<1\), [Rouché's theorem on the disk](../audits/literature/Sha23/Yin_U001.md#rouche-disk) applied to \(zA_0+tB_0\) puts all its roots in the open disk.
Indeed \(\deg B\le n-1=\deg A\), so \(zA_0\) has the full degree and \(|tB_0|<|zA_0|\) on the circle.
An exterior zero at \(t=1\) would persist for \(t\) close to one by the same theorem on a small disk about it, disjoint from the closed unit disk and with no boundary zero at \(t=1\).
This contradicts \(zA_0+B_0=R/G\) having an exterior root.

For \(u\in\mathbb T\) write
\[
 B+uzA=R+(u-1)zR'/n.
\]
The multiplier on the coefficient of \(z^j\) is \(1+(u-1)j/n\).
Its Szegő symbol is
\[
 \sum_{j=0}^n\binom nj\bigl(1+(u-1)j/n\bigr)z^j
                       =(1+z)^{n-1}(1+uz).
\]
The symbol has measure zero and the output has leading coefficient \(u\ne0\).
The de Bruijn–Springer inequality therefore gives \(m(B+uzA)\le m(R)\) for every \(u\).
The symbol and derivative bounds use [Pritsker, (1.1), Theorem 1.1 and Corollary 1.2, p. 256](https://math.okstate.edu/people/igor/multineq.pdf#page=2) at the [Pri08 source scope](../audits/literature/Pri08/readme.md).

The nonzero two-variable polynomial \(B(z)+uzA(z)\) has integrable log modulus by [Den09, §1](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Apply [Tonelli's theorem, Tao11, Theorem 1.7.15, pp. 200–201](../literature/pdf/Tao11--author-preliminary.pdf#page=216) to the positive and negative parts on the two Borel probability circles.
The linear factor formula in \(u\), using \(|z|=1\), gives
\[
 \int_{\mathbb T} m(B+uzA)\,d\nu(u)
   =\int_{\mathbb T}\log\max(|B(z)|,|A(z)|)\,d\nu(z)=\delta .
\]
This proves (1).

If \(n=N\) and \(H(z)=\varepsilon z^N H(1/z)\) is real with \(\varepsilon=\pm1\), differentiation gives \(B(z)=\varepsilon z^{N-1}A(1/z)\).
The two moduli are then equal on the circle, contradicting (1).
This special case also follows from Cohn's criterion as stated by [Lalín and Smyth, pp. 85–86](https://www.maths.ed.ac.uk/~chris/papers/Lalin_Smyth2013.pdf#page=2).
Their [Theorem 1, p. 87](https://www.maths.ed.ac.uk/~chris/papers/Lalin_Smyth2013.pdf#page=3) has \(h=A\), degree \(N-1\), delay one and sign \(\varepsilon\) in this case.

<a id="height"></a>
## The minimum height of an integer presentation

For integral \(H\), the polynomials \(R,A,B,G,A_0,B_0\) are rational, so \(q\) is finite.
Scaling (1) gives (2) since \(m(qA_0)=\log q\).
The pair \(qB_0,qA_0\) is coprime over \(\mathbb Q\) and has no common integer content greater than one.
Indeed a common prime in the contents would divide the leading coefficient \(q\) of \(qA_0\), contradicting minimality.

Let \(U/V=B/A\) with nonzero integer Laurent polynomials \(U,V\).
After a common monomial shift we may take ordinary polynomials.
By coprimality, \(U=TqB_0\) and \(V=TqA_0\) for one nonzero \(T\in\mathbb Q[z]\).
Write \(T=(a/b)T_0\) with \(T_0\) primitive integral, \(b>0\) and \(\gcd(a,b)=1\).
By [Gauss's lemma, Hun74, III.6.11, pp. 162–163](../literature/pdf/Hun74.pdf#page=188), \(b\) divides both contents of the reduced integer pair, hence \(b=1\).
It follows that \(h(U,V)=m(T)+\log q+\delta\ge\log q+\delta\), with monomial shifts contributing zero.
The height in (2) is at most \(\log Q+M\) under the hypotheses of (3).
The [uniform comparison](Yin_C_G0934_v4.md#comparison) would force \(|qB_0|\le|qA_0|\) everywhere if \(\delta<\eta(\log Q+M)\).
This contradicts (1) and proves (3).

<a id="denominator"></a>
## An exact formula after cancellation

Continue with integral \(H\).
Use the positive gcd of the coefficients for \(\operatorname{cont}\) of a nonzero integer polynomial.
Write the factorization over \(\mathbb Q\) as
\[
 R=\prod_{i=1}^s(D_i/c_i)^{e_i},\qquad
 D=\prod_i D_i,\qquad L=\prod_i c_i,\qquad
 V=\prod_i D_i^{e_i}=\lambda R,\qquad \lambda=\prod_i c_i^{e_i}.
\]
Here the \(D_i\) are distinct primitive irreducible integer polynomials with positive leading coefficients \(c_i\), and \(e_i\ge1\).
In particular \(V\) is the primitive representative of \(R\).
Set
\[
 U=\sum_i e_i D_i'\prod_{h\ne i}D_h,\qquad
 b=\gcd(n,\operatorname{cont}U).
\]
Then
\[
 \boxed{\quad q=L\,\frac n b,\qquad
       b=\gcd(n,\operatorname{cont}V'),\qquad
       L\mid\lambda\mid\binom Nk .\quad}                               \tag{4}
\]
The corresponding least denominator before cancellation is \(\lambda n/b\).

Indeed \(G=\gcd(R,R')=\prod_i(D_i/c_i)^{e_i-1}\), since in characteristic zero each distinct root loses exactly one occurrence on taking the gcd with the derivative.
Here and below we use [formal derivatives and multiple roots, Hun74, III.6.9–6.10, pp. 161–162](../literature/pdf/Hun74.pdf#page=187).
Thus
\[
 zA_0+B_0=R/G=D/L,\qquad
 A_0=\frac{U}{nL},\qquad V'=U\prod_i D_i^{e_i-1}.
\]
By Gauss's lemma \(D\) and \(\prod_i D_i^{e_i-1}\) are primitive, giving \(\operatorname{cont}V'=\operatorname{cont}U\).
A positive integer \(q'\) clears \(A_0,B_0\) exactly when it clears \(A_0,D/L\).
Primitivity forces \(q'=Lt\) for an integer \(t\), and the remaining requirement is \(n\mid t\operatorname{cont}U\).
The least positive \(t\) is \(n/b\).
Before cancellation the same argument applies to \(R=V/\lambda\) and \(A=V'/(n\lambda)\), with \(\operatorname{cont}V'=\operatorname{cont}U\).
Finally \(H^{(k)}/k!=\binom Nk R\) is integral by differentiation of each monomial.
Since \(V\) is primitive with leading coefficient \(\lambda\), this proves the divisibilities in (4).

For example, take \(H=z^{16}-12z^{15}+60z^{14}-175z^{13}\).
Termwise differentiation gives
\[
 R_3=(z-1/2)^2(z-5/4),\qquad R_2=(z-1/2)(z-1).
\]
Thus \(m(H)\ge m(R_3)>0\) and \(n=3\).
Here \(V=(2z-1)^2(4z-5)\), so \(\lambda=16\), \(L=8\) and \(b=3\) since \(V'=48z^2-72z+24\).
The least denominator drops from \(16\) to \(8\).
This example tests cancellation for general monic inputs.

<a id="nonmonic"></a>
### A simple exterior factor with nonunit leading coefficient

If \(0<\mu\le1/5\), at least one \(D_i\) containing an exterior root has \(e_i=1\), \(c_i\ge2\) and is nonreciprocal.
Consequently \(L\ge2\) even after all common factors have been removed.

To see this, take \(z\in\mathbb T\) away from the roots of \(R\).
The identity
\[
 |A|^2-|B|^2=|R|^2\left(\frac2n\operatorname{Re}\frac{zR'}R-1\right)
\]
follows by expanding \(B=R-zA\).
For a root \(\alpha\) of modulus at most one,
\[
 \operatorname{Re}\frac z{z-\alpha}
       =\frac12+\frac{1-|\alpha|^2}{2|z-\alpha|^2}\ge\frac12 .
\]
For a real factor \(F(z)=\pm z^r F(1/z)\), differentiating and dividing gives
\[
  \frac{zF'(z)}{F(z)}
   =r-\frac{z^{-1}F'(z^{-1})}{F(z^{-1})}
   =r-\overline{\frac{zF'(z)}{F(z)}}\qquad (|z|=1).
\]
Its contribution to \(\operatorname{Re}(zR'/R)\) per occurrence is \(r/2\).
If every factor with an exterior root were reciprocal up to sign, summing would give \(|B|\le|A|\) off the finite zero set, contradicting (1).
Choose an exterior factor violating that symmetry.
Its exponent is one by simplicity of the exterior root.
If \(c_i=1\), its positive logarithmic measure is at most \(m(R)\le1/5\), since all the factors \(D_j/c_j\) are monic.
This contradicts [Smyth's theorem, Smy71, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) for its exterior algebraic integer root.
Indeed \(e^{1/5}<5/4\) by the geometric series and \(5/4\) lies below the real root greater than one of \(x^3-x-1\).
This also explains why integrality of the stopped monic polynomial alone is already impossible in this range.

<a id="primes"></a>
## Which prime powers survive in the denominator

Write \(V=\sum_{j=0}^n f_jz^j\) and use the prime valuation normalized by \(v_p(p)=1\), with \(v_p(0)=+\infty\).
For each prime \(p\) put \(a=v_p(n)\).
Then
\[
 \begin{aligned}
 t_p&=\min\left\{a,\ \min_{1\le j\le n}\bigl(v_p(j)+v_p(f_j)\bigr)\right\},\\
 v_p(q)&=v_p(L)+a-t_p .
 \end{aligned}                                                        \tag{5}
\]
In fact \(t_p=v_p(b)\) by (4) and the coefficients of \(V'\).
Equivalently, for \(0\le c\le a\), one has \(t_p\ge c\) exactly when
\[
         p^{\max(0,c-v_p(j))}\mid f_j\qquad(1\le j\le n).
\]
No condition on the constant coefficient is needed.
Primes not dividing \(n\) contribute just their exponents in \(L\).

For \(p\mid n\), one has \(t_p\ge1\) if and only if \(\overline V\in\mathbb F_p[z^p]\), where the bar denotes reduction modulo \(p\).
This is equivalent to every finite root of \(\overline V\) in an algebraic closure having multiplicity divisible by \(p\).
Indeed the derivative vanishes precisely when only powers divisible by \(p\) occur, and over \(\mathbb F_p\) such polynomials are \(p\)-th powers.
Conversely a polynomial with all root multiplicities divisible by \(p\) is a \(p\)-th power over the algebraic closure and has zero derivative.
The reduction is nonzero by primitivity, and a constant reduction is allowed.
In terms of the individual reductions the multiplicities to test are
\[
       \sum_i e_i\,\operatorname{ord}_x(\overline D_i)
                   \qquad (x\in\overline{\mathbb F}_p).
\]
These sums include collisions and repeated roots within a single reduction.
For example, if \(p\nmid L\) and \(\overline D\) is squarefree, a factor containing an exterior root supplies a simple root of \(\overline V\), so \(v_p(q)=a\).

For **squarefree \(n\)** this gives the entire formula
\[
 \boxed{\qquad q=L\prod_{\substack{p\mid n\\
                 \overline V\notin\mathbb F_p[z^p]}} p .\qquad}      \tag{6}
\]
The product is empty when \(n=1\).
The product counts an additional factor of \(p\) even if \(p\mid L\).
For example, \(H=z^4+z^3+12z^2\) gives \(R_2=z^2+z/2+2\) and \(R_1=z+1/4\).
Here \(n=2\), \(V=2z^2+z+4\) is squarefree, and \(L=2,\ q=4\).

For general \(n\), membership in \(\mathbb F_p[z^p]\) guarantees only the first cancellation at that prime.
For example, for any prime \(p\) take \(H=z^{p^2}+pz+2\).
The constant term forces an exterior root, while the normalized derivative is \(z^{p^2-1}+1/p\) with all roots in the open disk.
Thus \(n=N=p^2\), \(V=H\), \(L=1\), \(t_p=1\) and \(q=p\), even though \(\overline V\in\mathbb F_p[z^{p^2}]\).
This example concerns (5) without the small-measure or reciprocity restriction.

<a id="coefficients"></a>
### Tests on the coefficients before differentiation

Write \(H=\sum_{i=0}^N h_i z^{N-i}\), \(h_0=1\).
First, the part \(q/L\) can be computed without factoring for **all** primes, including \(p\le k\).
Put
\[
 Y_j=H^{(j)}/j!,\qquad
 u_j=\operatorname{cont}Y_j
     =\gcd_{0\le i\le N-j}\left(\binom{N-i}{j}h_i\right)
                    \qquad(j=k,k+1).
\]
Then \(Y_k=u_k V\), since the polynomials are proportional with positive leading coefficients and \(V\) is primitive.
Differentiation gives \(u_k V'=(k+1)Y_{k+1}\), hence
\[
 \lambda=\frac{\binom Nk}{u_k},\qquad
 b=\gcd\left(n,\frac{(k+1)u_{k+1}}{u_k}\right).
\]
The second argument is an integer even when \(u_k\) is divisible by a prime of \(n\).

Suppose \(p\mid n\) and \(p>k=N-n\).
Then \(p\nmid L\), and for \(0\le c\le a=v_p(n)\) we have
\[
 \boxed{\quad v_p(q)\le a-c
 \quad\Longleftrightarrow\quad
 p^c\mid h_i\prod_{t=0}^{k}(i-t)\qquad(0\le i\le N).\quad}             \tag{7}
\]
In particular, when \(p\) divides \(n\) exactly once and \(p>k\),
\[
 p\nmid q\quad\Longleftrightarrow\quad
 \overline H\in\sum_{t=0}^{k} z^t\mathbb F_p[z^p].                    \tag{8}
\]
For \(1\le c\le a\) the left side of (7) implies
\[
      \overline H\in\sum_{t=0}^{k} z^t\mathbb F_p[z^{p^c}].
\]
In this case the multiplicity of **every** root of \(\overline H\) is congruent to one of \(0,\ldots,k\) modulo \(p^c\).

Indeed \(\binom Nk=\prod_{t=1}^k(n+t)/k!\) is a \(p\)-unit, including \(k=0\).
Thus \(\lambda,L\) in (4) are \(p\)-units as well.
Since \(V'=\lambda H^{(k+1)}/(k!\binom Nk)\), the requirement \(t_p\ge c\) tests precisely the divisibility by \(p^c\) of the integers
\[
              h_i\prod_{t=0}^{k}(N-i-t)\qquad(0\le i\le N),
\]
where the terms with \(i\ge n\) vanish.
As \(N=n+k\equiv k\bmod p^c\), the product following \(h_i\) is congruent to \((-1)^{k+1}\prod_{t=0}^k(i-t)\) modulo \(p^c\), giving (7).
At most one of the \(k+1\) consecutive integers is divisible by \(p\).
Thus whenever \(p\nmid h_i\) the condition forces \(i\bmod p^c\) into \(0,\ldots,k\), and the same holds for \(N-i\).
For \(c=1\) this support restriction suffices, giving (8) when \(a=1\).
For the multiplicity assertion, translation \(z\mapsto x+z\) preserves the indicated sum of spaces over \(\overline{\mathbb F}_p\) because \((x+z)^{p^c}=x^{p^c}+z^{p^c}\).
The lowest surviving exponent is the multiplicity at \(x\).

<a id="leading"></a>
### Two necessary conditions at infinity

Let \(a_1=h_1\) and \(T_2\) be the sum of the squares of all roots of \(H\).
For \(N\ge2\),
\[
 \frac BA=\frac{a_1}{N}
 +\frac{n-1}{N-1}\left(\frac{a_1^2}{N^2}-\frac{T_2}{N}\right)z^{-1}
 +O(z^{-2})\qquad (z\to\infty).                                      \tag{9}
\]
The two displayed coefficients belong respectively to \(q^{-1}\mathbb Z\) and \(q^{-2}\mathbb Z\).
Indeed the full coefficient relation is
\[
       [z^{j-i}]R_j=h_i\,\frac{\binom ji}{\binom Ni}
                     \qquad(0\le i\le j\le N).                       \tag{10}
\]
It follows by differentiating each term of \(H\).
For \(n\ge2\), the coefficients of \(R\) immediately after the leading one are \(r_1=na_1/N\) and \(r_2=n(n-1)h_2/(N(N-1))\).
Dividing \(B\) by \(A\) at infinity gives \(r_1/n\) and \(2r_2/n-(n-1)r_1^2/n^2\).
Expanding the square of the sum of the roots gives \(2h_2=a_1^2-T_2\), proving (9).
For \(n=1\), \(A=1\) and \(B=a_1/N\), which also gives the constant ratio when \(N=1\).
The denominator bounds follow by performing the same division with the integer polynomials \(qB_0,qA_0\), since \(qA_0\) has leading coefficient \(q\) and \(\deg B_0\le\deg A_0\).
In particular \(N/\gcd(N,a_1)\mid q\), even after cancellation.
A sequence with \(0<|a_1|=o(N)\) must therefore have \(q\to\infty\).

<a id="criterion"></a>
## A conditional transfer retaining all reciprocal coefficients

Let \(\mathfrak m_d\) denote the minimum positive logarithmic measure among nonzero integer polynomials of degree at most \(d\), including constants.
Use the [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) with
\[
 P\in\mathbb Z[z]\ \text{monic},\qquad d=\deg P\ge1,\qquad
 0<m(P)=\mathfrak m_d<\mathfrak m_{d-1},\qquad m(P)\le1/5 .
\]
They are irreducible reciprocal unit polynomials of degree \(d=2g\).
The cited reduction uses the [nonreciprocal gap](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) below the threshold verified above and has [independent review in R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).

For each such \(P\) allow \(H=PC\) for any monic product \(C\) of cyclotomic polynomials, with repetitions and the empty product permitted.
Then \(H\) is integral, \(m(H)=m(P)\), and \(H\) is reciprocal up to sign since each cyclotomic root multiset is invariant under inversion.
Write \(n(P,C),q(P,C)\) for the quantities above.

**Proposed arithmetic bound.**
There exists an integer \(Q\ge1\) such that for every such \(P\) there exists a cyclotomic product \(C\) with
\[
             n(P,C)\ge g,\qquad q(P,C)\le Q .                        \tag{11}
\]
If (11) holds, every nonzero \(f\in\mathbb Z[z]\) of positive logarithmic measure satisfies
\[
       m(f)\ge\min\{1/5,\eta(\log Q+1/5)\}.
\]
Indeed if \(m(f)\le1/5\), choose the least degree attaining \(\mathfrak m_{\deg f}\).
It is positive since \(\mathfrak m_0=\log2\), and a minimizer can be made monic by a sign change since a larger absolute leading coefficient would cost at least \(\log2\).
It gives one of the specified records with \(m(P)\le m(f)\).
Apply (3) to its witness in (11).

The degree condition alone can always be met.
Take \(C=z^l-1\) with \(l>d\) and let \(l\) tend to infinity for the fixed \(P\).
The first \(g\) coefficients after the leading one of \(H\) are those of \(P\).
By (10), \(R_g\) tends coefficientwise to \(z^g\).
Eventually the sum of the absolute values of its lower coefficients is less than one, which excludes every zero of modulus at least one.
The normalized derivative inequality then gives \(n>g\).
This choice supplies no uniform control of \(q\).

For specified \(d,C,n\) with \(n\ge g\), even the rational function \(B/A\) determines the original monic \(P\).
Indeed
\[
                  \frac{R'}R=\frac{n}{z+B/A}
\]
determines the monic \(R\) by its roots and their multiplicities, which are the poles and residues of this logarithmic derivative.
Equation (10) recovers \(h_1,\ldots,h_g\).
Division from the leading end by the known monic \(C\) recovers the first \(g\) coefficients after the leading one of \(P\), and reciprocity gives the rest.
For fixed \(C,n\) the map to these \(g\) coefficients of \(R\) is triangular with nonzero diagonal on the [rational perturbation space of C910 v16](Yin_C_G0910_v16.md#observations).
This gives rank \(g\) at the level of the observations before forming the quotient.
The recovery uses the whole ratio and the stated data, with no claim that the scalar \(q\) determines \(P\).

The exact negation of the proposed bound requires, for every integer \(Q\ge1\), a record in the stated class for which **every** cyclotomic product \(C\) has \(n(P,C)<g\) or \(q(P,C)>Q\).
Such failure alone gives no convergence of the record measures to zero.
Conversely, on any sequence of these records with \(m(P)\to0\), (3) forces the minimum of \(q(P,C)\) over the nonempty set of \(C\) with \(n(P,C)\ge g\) to tend to infinity.
Even a bounded subsequence of those minima on every putative shrinking sequence would suffice to exclude that alternative.

<a id="calibration"></a>
## Three exact comparisons for Lehmer's polynomial

Take
\[
 P=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1,\qquad
 H_\ell=(z+1)^\ell P,\qquad \ell\in\{0,1,8\}.
\]
The [degree-ten record identification in C901 v377](Yin_C_G0901_v377.md#records) uses the [reported catalogue exhaustion](../audits/literature/Mos26/readme.md#complete-small-cores) through degree ten, at the [reviewed scope of R562 v1494](../audits/reviews/Yin_R_G0562_v1494.md#finding).
Its one exterior root lies between \(1.176\) and \(1.177\), so \(0<m(P)<1/5\) since \(e^{1/5}>1.2\).
The calculations for the specified polynomial below are independent of catalogue completeness.

The exact results are
\[
 \begin{array}{c|rrr|rrr}
 \ell &N&k&n&L&b&q\\ \hline
 0&10&1&9&10&1&90\\
 1&11&1&10&11&2&55\\
 8&18&2&16&153&1&2448
 \end{array}                                                         \tag{12}
\]
In the last row \(a_1=9\), \(h_2=36\) and \(T_2=9\).
Even before locating the stopping degree exactly, (9) gives \(1/2\) and \(-(n-1)/68\).
For \(5\le n<18\), the first condition makes \(q\) even and the second forces \(17\mid q\).
Thus the two coefficients together force \(34\mid q\).

<a id="location"></a>
### Locating the three stopping degrees

Use the proposed values of \(k\) in (12), and set \(\sigma_0=\sigma_1=0,\ \sigma_8=6\) and \(\tau_0=\tau_1=0,\ \tau_8=5\).
For this calculation define \(J_\ell,K_\ell\) by
\[
 \frac{H_\ell^{(k)}}{k!}=(z+1)^{\sigma_\ell}J_\ell,\qquad
 \frac{H_\ell^{(k+1)}}{(k+1)!}=(z+1)^{\tau_\ell}K_\ell .
\]
In descending order of powers, direct differentiation gives the coefficient lists
\[
\begin{aligned}
 J_0&:\ (10,9,0,-7,-6,-5,-4,-3,0,1),\\
 J_1&:\ (11,20,9,-8,-14,-12,-10,-8,-3,2,2),\\
 J_8&:\ (153,306,189,-69,-189,-177,-141,-109,-36,33,36).
\end{aligned}
\]
For the last list use \(J_8=28P+8(z+1)P'+(z+1)^2P''/2\).
The values of the three \(J_\ell\) at one are \(-5,-11,-4\), respectively.
Each has positive leading coefficient and hence a real root greater than one.

We verify that each \(K_\ell\) has all roots in the open unit disk.
Here \(K_0=J_0'/2\), \(K_1=J_1'/2\) and \(K_8=(6J_8+(z+1)J_8')/3\).
For \(r=\deg K_\ell\) form
\[
 W_\ell(s)=\frac{(1-s)^r}{d_\ell}
             K_\ell\left(\frac{1+s}{1-s}\right)
           =E_\ell(-s^2)+s O_\ell(-s^2),
 \qquad (d_0,d_1,d_8)=(2,1,8).
\]
The degrees \(r\) are \(8,9,10\), respectively.
Expanding a term \(z^j\) as \((1+s)^j(1-s)^{r-j}\) before division by \(d_\ell\) gives the following lists in **ascending** powers of \(s\).
\[
\begin{aligned}
 W_0&:\ (13,298,910,1554,1560,942,386,86,11),\\
 W_1&:\ (47,1341,4236,7252,7794,4710,2172,516,87,5),\\
 W_8&:\ (196,4729,15869,24354,30634,15844,10140,1950,690,35,7).
\end{aligned}
\]
In particular the coefficient of \(s^r\) is nonzero, excluding a root of \(K_\ell\) at \(-1\).

The rows indexed by \(\ell\) give the signs of \((E_\ell(y),O_\ell(y))\) by substitution.
A dot marks an unused entry.
\[
 \begin{array}{c|rrrrrrrrrr}
 y&0&1/10&1/2&1&2&4&10&40&60&100\\ \hline
 0 &++&-+&--&+-&++&-+&--&+-&\cdot&\cdot\\
 1 &++&-+&--&+-&++&-+&--&+-&\cdot&++\\
 8 &++&-+&--&+-&++&-+&--&+-&++&-+
 \end{array}
\]
At the two nonintegral arguments one can evaluate the signs after multiplying by the positive denominator raised to the degree.
Reading the changes in each component separately accounts for all roots by the degrees.
Both polynomials have simple positive roots alternating strictly, beginning with a root of \(E_\ell\).
There are respectively \(4,4,5\) roots of \(E_\ell\) and \(3,4,4\) roots of \(O_\ell\).

For completeness, write the zeros of \(E_\ell\) as \(x_1<\cdots<x_m\).
Partial fractions give
\[
 \frac{O_\ell(y)}{E_\ell(y)}
        =c+\sum_{j=1}^m\frac{\gamma_j}{x_j-y},
 \qquad \gamma_j=-\frac{O_\ell(x_j)}{E_\ell'(x_j)}>0.
\]
Indeed \(O_\ell(x_j)\) has sign \((-1)^{j-1}\) and \(E_\ell'(x_j)\) has sign \((-1)^j\) by alternation and positivity at zero.
Here \(c=0\) for the two unequal degrees and \(c=5/87\) in the equal-degree case.
For \(\operatorname{Re}s\ge0\), away from the poles, every term
\[
 \frac{s}{x_j+s^2}
       =\frac12\left(\frac1{s-i\sqrt{x_j}}+\frac1{s+i\sqrt{x_j}}\right)
\]
has nonnegative real part.
Thus \(W_\ell(s)/E_\ell(-s^2)\) has real part at least one.
At a pole \(s=\pm i\sqrt{x_j}\), \(sO_\ell(x_j)\ne0\).
It follows that \(W_\ell\) has no roots in the closed right half-plane.
This is the sufficient direction of the Hermite–Biehler test in [Ellard and Šmigoc, arXiv:1701.07912v1, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/1701.07912#page=1), here with positive leading and next coefficients and alternating positive square roots of the displayed zeros.

Any root \(z\ne-1\) of \(K_\ell\) with \(|z|\ge1\) would give a root \(s=(z-1)/(z+1)\) of \(W_\ell\) with \(\operatorname{Re}s=(|z|^2-1)/|z+1|^2\ge0\).
The factors removed from the next derivatives have only the circle root \(-1\).
Consequently \(R_{N-k}\) has an exterior root and \(R_{N-k-1}\) has none in all three cases.
Monotonicity of the measures proves the stopping degrees in (12).

<a id="arithmetic"></a>
### Computing the three reduced denominators

The three \(J_\ell\) are primitive by their coefficient lists.
They are squarefree over \(\mathbb Q\), as the following reductions certify.
A repeated primitive factor would retain its degree at any prime not dividing the leading coefficient of \(J_\ell\) and would divide both reductions of \(J_\ell,J_\ell'\).

* Modulo three, \(J_0'\) reduces to \(z^3\) and \(J_0(0)=1\).
* Modulo three, \(J_1-(z+1)J_1'\) reduces to \(-z^3\) and \(J_1'(0)=2\).
* Modulo seven, the successive nonzero remainders for \(J_8,J_8'\), each scaled to be monic, are
  \[
  \begin{gathered}
    z^8+2z^7+5z^5+2z^4+z^3+6z+6,\\
    z^7+5z^6+z^5+z^4+5z^3+2z^2+6z,\qquad z+2,\qquad 1.
  \end{gathered}
  \]
  Also \(J_8(-1)=28\ne0\) over \(\mathbb Q\).

It follows that \(V=(z+1)^{\sigma_\ell}J_\ell\) in each row, with \(G=1,1,(z+1)^5\), respectively.
Thus \(L\) is the corresponding leading coefficient of \(J_\ell\).
For \(\ell=0\) the derivative modulo three above gives \(b=1\) at \(n=9\).
For \(\ell=1\), apply (8) with \(k=1\) to \(2,5\mid10\).
Both residue classes are allowed at two, while \(h_2=1\) violates the restriction at five.
Thus \(b=2\).
For \(\ell=8\) the derivative of \(V\) modulo two is
\((z+1)^6(z^6+z^4+z^2+1)\ne0\), so \(b=1\) at \(n=16\).
Formula (4) now gives all three denominators.
These are tests of the indicated choices of \(C\) and give no lower bound for the minimum over other padding polynomials.

<a id="scope"></a>
## Project proof and scope of the inputs

This proof draft is a project deduction for Sheng Yin under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [whole-polynomial question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The coordinating researcher supplied the domination lemma and asked for an application with a prior height bound outside the positive moment construction.
The assigned research agent proposed stopping at the last derivative with an exterior root and began this proof on 2026-12-15T18:13 UTC.
The proof develops the reduced denominator, its prime restrictions and the exact checks in (12).
The uniform existence assertion (11) remains open.

The direct project input to (3) is the [selected comparison in C934 v4](Yin_C_G0934_v4.md#decision-integrated-positive-expansion), specifically [the lemma and its one-circle proof](Yin_C_G0934_v4.md#comparison).
[R1938](../audits/reviews/Yin_R_G1938_v1.md#finding) covers that statement and argument, including the strict threshold and content convention.
Only the one-variable comparison is needed here.
The [convolution step of C917 v193](Yin_C_G0917_v193.md#transfer), reviewed in [R1897](../audits/reviews/Yin_R_G1897_v1.md#finding), uses the same unsigned multiplier convention as [L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels).
Here the symbols vary over the unit circle, and their average measures the excess at a single derivative.
No heat-flow or factor-existence hypothesis from that argument enters (1).
The [integral normalized derivative classification in C875](Yin_C_G0875_v1.md#statement) concerns an integral polynomial and an integral first normalized derivative.
Here the two entries can be rational before simultaneous scaling and can have a nonconstant common factor.

The source checks on 2026-12-15 UTC used the retained Mahler, derivative, multiplier and disk comparison evidence linked above.
The coefficient convention and both inequalities on p. 256 of Pritsker's chapter were also checked directly in the linked author-hosted text.
The [Hungerford passages](../literature/pdf/Hun74.pdf#page=187) on formal derivatives, root multiplicity and primitive products and the [Tonelli statement](../literature/pdf/Tao11--author-preliminary.pdf#page=216) were checked in the retained editions.
These standard inputs are used at statement scope, with polynomial division over fields as in [Hun74-U007](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals).
The searches for Cohn's derivative criterion and the Hermite–Biehler interlacing criterion located the linked statements of Lalín and Smyth and of Ellard and Šmigoc.
They supply attribution for the respective steps proved directly above.
No new audit of the source proofs is claimed.
The earlier reviews cited here concern their indicated inputs only.

## Assessment history

### Decision last-exterior-derivative

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:33 |
| status | proved |
| reason | Derivative contraction bounds the strictly positive excess at the last exterior step. The exact reduced denominator is the arithmetic cost of applying the domination lemma. The calibrations show why the first coefficient alone does not determine it. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The derivative stopping degree, inequalities (1)–(3), exact arithmetic of (4)–(10), the [record test](#criterion) and all three calibrations in (12). |
| argument | [Stopping and bounds](#proof) | Monicity, exterior simplicity, cancellation, strict positivity, all phase bounds, both integration orders, reciprocity and the Cohn attribution in LS13, pp. 85–87. |
| argument | [Minimum height](#height) | Joint content, every Laurent presentation, attainment, unchanged excess and strict threshold in (3). |
| argument | [Exact denominator](#denominator) | Formula (4), divisibility, both minima before and after the gcd and the degree-sixteen example. |
| argument | [Exterior factor](#nonmonic) | Logarithmic derivative comparison, multiplicity, the small-measure threshold and nonunit leading coefficient. |
| argument | [Prime tests](#primes) | (5)–(6), prime powers, all finite multiplicities, constant reductions, squarefree cases and both examples. |
| argument | [Original coefficients](#coefficients) | Both contents at every prime, units for primes above the derivative order, (7)–(8), support and translated multiplicities. |
| argument | [Expansion](#leading) | (9)–(10), degree-one cases, denominator powers, divisibility and divergence. |
| argument | [Conditional transfer](#criterion) | All records, padding limit, full recovery, rank, (11) as a hypothesis, minimum bound, exact negation and both sequence implications. |
| argument | [Calibration](#calibration) | Polynomial, record qualification, exterior interval, all entries of (12) and the necessary factor 34. |
| argument | [Root locations](#location) | All lists and used signs, interlacing, partial fractions, poles, disk map, removed factors and Hermite–Biehler attribution in ES17, Theorem 1.1. |
| argument | [Reduced arithmetic](#arithmetic) | Three primitivity and squarefreeness certificates, modular remainders, gcds, contents and denominators. |
| argument | [Inputs and scope](#scope) | Actual dependence, attribution, comparison-only claims and open existence question. |
| dependency | [v4 selection](Yin_C_G0934_v4.md#decision-integrated-positive-expansion) | Adoption of the comparison and its one-circle proof with R1938. |
| dependency | [v4 comparison](Yin_C_G0934_v4.md#comparison) | Pair height and excess, (5) for one circle, uniformity at fixed height and no content assumption. |
| dependency | [v4 proof](Yin_C_G0934_v4.md#one-variable) | Entire proof on one circle including (6), stabilized relations and the kernel lower bound. |
| dependency | [Record selection](Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of (9) and R1890 only. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Degree-bounded minima, strict decreases, irreducible reciprocal units, even degree and the shrinking sequence implication. |
| dependency | [Reciprocal coordinates](Yin_C_G0910_v16.md#observations) | Rational affine observations and dimension of the perturbation space only. |
| dependency | [Record polynomials](Yin_C_G0901_v377.md#statement) | Identification of the degree-eight and degree-ten polynomials. |
| dependency | [Record identification](Yin_C_G0901_v377.md#records) | Exhaustion through degree ten, exact comparisons, trace location and rational intervals. |
| dependency | [Reduced competitors](Yin_C_G0901_v163.md#rows) | Subplastic record reduction for the finite comparison only. |
| dependency | [Mos26 scope](../audits/literature/Mos26/readme.md#complete-small-cores) | May 2026 full catalogue and its stated completeness as used through degree ten. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | §1, probability measure, logarithmic integrability, monomial invariance and root formula with boundary zeros. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1), Theorem 1.1 and Corollary 1.2 for complex coefficients. |
| dependency | [Normalized differentiation](../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Degree normalization including constant output and the resulting log bound. |
| dependency | [Multipliers](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned Szegő coefficient rule and measure-one bound, with source scope on lines 14–21. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, both strict disk comparisons with multiplicities. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, both orders for nonnegative Borel functions on finite measure spaces. |
| dependency | [Hun74 field division](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial Euclidean division, gcd and Bézout over fields. |
| dependency | [Hun74 derivatives](../literature/pdf/Hun74.pdf#page=187) | III.6.9–6.10, pp. 161–162, derivative and multiplicity criteria with the field hypotheses. |
| dependency | [Hun74 content](../literature/pdf/Hun74.pdf#page=188) | III.6.11, pp. 162–163, multiplicativity over the integers up to units. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold in the exterior factor and record arguments. |
| dependency | [Cyclotomic factors](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Definition, factorization of \(z^l-1\) and integral coefficients, pp. 3 and 6. |
| support | [Earlier convolution](Yin_C_G0917_v193.md#transfer) | Matching unsigned convention only, with no heat or factor assumption. |
| support | [Earlier classification](Yin_C_G0875_v1.md#statement) | Comparison only with the integral first normalized derivative hypothesis. |
| support | [R1938](../audits/reviews/Yin_R_G1938_v1.md#finding) | Independent coverage of the v4 comparison, one-circle proof and current short presentation argument. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9) through the reduction to even reciprocal records. |
| support | [R562 v1494](../audits/reviews/Yin_R_G0562_v1494.md#finding) | Independent coverage of the finite record comparison and J194 with external exhaustion retained. |
| support | [R1897](../audits/reviews/Yin_R_G1897_v1.md#finding) | Independent coverage of the earlier multiplier convention and the same finite record comparison. |
| review | [R1945](../audits/reviews/Yin_R_G1945_v1.md#finding) | Independent whole-proof review of the derivative bounds, minimality of the denominator, prime-power conditions, record implication and exact calibrations. |

## Current assessment

[Selected decision](#decision-last-exterior-derivative)
