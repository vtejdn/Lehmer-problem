---
author: Yin
---

# Real and integral completions of a prescribed Taylor tail at small logarithmic cost

<a id="origin"></a>
## Can the comparison for two blocks control the logarithmic determinant?

On 1 January 2027 UTC I developed these tests as a research delegate for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#completion) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [two divisions in C1025 v3](Yin_C_G1025_v3.md#division) and the [volume comparison in C1025 v4](Yin_C_G1025_v4.md#quotient) allow both ends of a multiple to be prescribed.
The common cyclotomic factor preserves the main term in the growth of the two volumes.
I ask whether one can also control the logarithmic mean of a pair of polynomials when the middle of the multiple specifies a numerator with a given remainder.

The [continuous approximation in L470 v1](../ledger/Yin_L_G0470_v1.md#real) motivates the first test, which fixes the length as a function of degree and includes the symmetry in [C904 v343, (7)](Yin_C_G0904_v343.md#statement).
The second test keeps that monomial prescription and examines every rounding in one specified basis.
The third allows all integral choices for a different unit remainder.
These are local deductions using the fixed inputs below.

<a id="statement"></a>
## Three tests at a common length

Use natural logarithms and probability arclength \(\nu\) as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero Laurent polynomial the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
Counting multiplicities, we use
\[
 m\left(cX^j\prod_i(X-z_i)\right)
 =\int\log\left|cX^j\prod_i(X-z_i)\right|\,d\nu
 =\log|c|+\sum_i\log^+|z_i|,\qquad
 \log^+x=\log\max(1,x).
\]
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of sufficiently large even degree \(d=2g\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Set
\[
 \ell=d^5,\qquad s=\ell/2,\qquad u=s-g,\qquad
 L=\ell+1,\qquad N=2\ell+d .
\]
Here \(L\) is the number of available numerator coefficients, \(2u+1=L-d\) is the number of free quotient coefficients before imposing symmetry, and \(N\) is the matrix size.
A lift of \(R\bmod P\) satisfies \(Y\equiv R\bmod P\), with \(\deg Y\le\ell\) unless another bound is specified.
We allow integral Laurent representatives of \(R\) and require nonzero values at all roots of \(P\).

For a single choice of complex coefficients put
\[
 \begin{aligned}
 h(Y,P)&=\int\log\max(|Y|,|P|)\,d\nu,\qquad
 h_2(Y,P)=\tfrac12\int\log(|Y|^2+|P|^2)\,d\nu,\\
 c_j&=[X^j]\,(Y/P)\quad(j\ge0),\qquad c_j=0\quad(j<0),\\
 A_N&=(c_{i-j})_{0\le i,j<N},\qquad
 q_N(Y,P)=\tfrac12\log\det(I+A_N^*A_N).
 \end{aligned}                                                        \tag{1}
\]
The series is formal at zero and the star is the complex adjoint.
For an arbitrary real lift we use (1) at its given coefficients.
For a lift with algebraic integer coefficients put
\[
 T(Y,P)=\mathbb E_\sigma h(Y^\sigma,P),\qquad
 Q_N(Y,P)=\mathbb E_\sigma q_N(Y^\sigma,P).
\]
The mean uses all embeddings of a common number field containing the data, with both members of each complex pair counted equally.
We allow any finite extension and require one simultaneous choice of the coefficients.
The finite part of the [joint height in C904 v313, (7)](Yin_C_G0904_v313.md#places) vanishes since the coefficients are integral and \(P\) is monic.
For integer coefficients these means coincide with \(h,q_N\).
At a rational lift with nonintegral coefficients, (1) omits the finite costs of the denominators.

**Real monomial completion.**
For every such \(P\) there is a real polynomial
\[
 Y_{\mathbb R}=X^s+P J,\qquad
 \deg J\le2u,\qquad J(X)=X^{2u}J(1/X)
\]
with
\[
 \boxed{\begin{aligned}
 0\le X^{-s}Y_{\mathbb R}(X)&\le1\quad (|X|=1),&
 \|Y_{\mathbb R}\|_2^2&\ll(\log d)/d^2,\\
 h_2(Y_{\mathbb R},P)&\le\mu+O((\log d)^2/d),&
 q_N(Y_{\mathbb R},P)/\ell&\le(2+d/\ell)\bigl(\mu+O((\log d)^2/d)\bigr).
 \end{aligned}}                                                       \tag{2}
\]
The norm is the ordinary Euclidean coefficient norm and the constants are absolute.
Below the coefficient sum of a polynomial means the sum of the absolute values of its coefficients.

**Rounding at the monomial remainder.**
For the remaining tests take a sufficiently large prime \(p\) and use
\[
 \begin{gathered}
 P_0(t)=t^{10}+t^9-t^7-t^6-t^5-t^4-t^3+t+1,\qquad
 P(X)=P_0(X^p),\qquad d=10p,\\
 t=X^p,\qquad n=s/p-5,\qquad u=pn .
 \end{gathered}                                                       \tag{3}
\]
For the coefficients of Lehmer's polynomial we use only the first row of [McM02, published edition, Table 6, p. 180](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum).
We verify the root data below.
Write \(\alpha>1\) for the exterior root of \(P_0\).
The polynomials \(P\) satisfy the hypotheses with fixed \(\mu=\log\alpha\).

For each root \(r\) of \(P_0\) put \(b_r=r^5/((1+r)P_0'(r))\), and define
\[
 \begin{aligned}
 H(t)&=t^5/P_0(t),\\
 B_n(t)&=-\sum_{|r|\ge1} b_r\sum_{j=0}^n t^j r^{-j-1}
            +\sum_{|r|<1} b_r\sum_{j=1}^n r^{j-1}t^{-j},\\
 G_n(t)&=H(-1)+B_n(t)+B_n(1/t),\\
 Y(G)&=X^s\bigl(1-t^{-5}P_0(t)G(t)\bigr)
       =X^s-P(X)X^{pn}G(X^p).
 \end{aligned}                                                        \tag{4}
\]
For \(G\) supported in \([-n,n]\) this gives a lift of \(X^s\bmod P\).
The real lift \(Y(G_n)\) is symmetric about \(s\), has a bounded number of bounded coefficients and satisfies \(q_N(Y(G_n),P)=O(\ell)\).
Let \(\mathcal C_n\) consist of all integer Laurent polynomials supported in \([-n,n]\) obtained by taking either the floor or the ceiling of each coefficient of \(G_n\).
This permits arbitrary dependence between choices, including equal choices at opposite indices.
Then as \(p\) tends to infinity,
\[
 \boxed{\qquad
 \min_{\widehat G\in\mathcal C_n}
          Q_N(Y(\widehat G),P)/\ell\longrightarrow\infty,
 \qquad Q_N(X^s,P)/\ell=O(1).
 \qquad}                                                              \tag{5}
\]
This test uses the real lift in (4), with no identification of that lift with the one in (2).

**A nonmonomial unit remainder.**
Write \(v(t)=t+t^{-1}-2\), \(v_0=v(\alpha)\).
There exist positive integers \(k\to\infty\) such that
\[
             v_0^k\alpha^{-\lfloor k\log_\alpha v_0\rfloor}
                    \longrightarrow 2^{1/11}.                         \tag{6}
\]
Along any such sequence choose any primes \(p\ge e^k\), and use (3) and the remainder
\[
 R=S_k(X^p)\bmod P,\qquad
 S_k(t)=t^{-k-1}v(t)^k=t^{-2k-1}(t-1)^{2k}.
\]
It is a unit with absolute resultant one and is distinct modulo \(P\) from every signed monomial.
The unique integer lift of degree below \(d\) has sum of absolute coefficients at most \(d^{O(1)}\).
There are real lifts of degree at most \(\ell\) with coefficient sums at most \(d^{O(1)}\) and
\[
              h_2(Y_{\mathbb R},P)=\mu+o(1),\qquad
              q_N(Y_{\mathbb R},P)/\ell\le(2+d/\ell)(\mu+o(1)).
                                                                         \tag{7}
\]
Writing \(\overline{\mathbb Z}\) for the algebraic integers, we have
\[
 \boxed{\qquad
 \inf_{\substack{Y\in\overline{\mathbb Z}[X]\\Y\equiv R\bmod P}}
               T(Y,P)\longrightarrow\infty,\qquad
 \inf_{\substack{Y\in\overline{\mathbb Z}[X],\ \deg Y\le\ell\\Y\equiv R\bmod P}}
               Q_N(Y,P)/\ell\longrightarrow\infty .
 \qquad}                                                              \tag{8}
\]
The first infimum allows every finite degree.
The denominator in both infima is exactly \(P\).

<a id="costs"></a>
## The fixed diagonals and the two height comparisons

Since \(P(0)=1\), the class of \(X^{-1}\) is represented by \(-(P(X)-1)/X\).
Let \(R_0\) be the polynomial remainder of degree below \(d\).
For \(\deg Y\le\ell\), monic division gives \(Y=R_0+PJ_0\), with \(\deg J_0\le\ell-d\), over the coefficient ring of the lift.
Thus \(c_j=[X^j]\,(R_0/P)\) for every \(j>\ell-d\).
In the integral case the first \(\ell-d+1\) Taylor coefficients are freely integral since the series for \(R_0/P\) is integral.
For \(Y=X^s+PJ\), writing \(p_i=[X^i]\,(1/P)\) for \(i\ge0\) and \(p_i=0\) for \(i<0\), we have \(c_j=p_{j-s}+[X^j]J\), with the added term zero for \(j>2u\).
This is the tail in [C904 v343, (4)](Yin_C_G0904_v343.md#tail).

At the given complex coefficients the [upper bound argument of C904 v343](Yin_C_G0904_v343.md#upper) gives
\[
 q_N(Y,P)\le N h_2(Y,P).
\]
Indeed \(|P|^2+|Y|^2>0\) on the circle, so the [analytic normalization of C904 v338](Yin_C_G0904_v338.md#compression) applies with scale one.
Writing \(O\) for the zero-free analytic function there with \(O(0)=e^{h_2(Y,P)}\), the truncated multiplication map with matrix \(L_N(P/O)[I_N\ \ A_N]\) is a contraction.
Here \(L_N\) uses the ascending monomials modulo \(X^N\).
Its first factor is triangular with diagonal \(e^{-h_2(Y,P)}\).
Taking the determinant of the product with the adjoint, and using the identical singular values of \(A_N\) and its adjoint, gives the bound.
Only this single-embedding argument is used for the real upper estimates.

For integral lifts the hypotheses of [C904 v343, (1)–(3)](Yin_C_G0904_v343.md#statement) hold since the roots of \(P\) are distinct units and no prescribed value vanishes.
In the [monic resultant convention of JT26, arXiv 2610.33631v1, Section 2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions), the resultant is the product of those values.
For the monomial its modulus is one by \(P(0)=1\), and we verify the same modulus for \(S_k\) below.
We obtain
\[
 T(Y,P)\le Q_N(Y,P)/\ell
       \le (2+d/\ell)\bigl(T(Y,P)+\tfrac12\log2\bigr).                 \tag{9}
\]
In particular a uniform upper bound for the logarithmic determinant in (5) or (8) after division by \(\ell\) would give a uniform bound on the joint height.

<a id="peaks"></a>
## A real symmetric lift at all the roots

For (2) put
\[
 M=\left\lfloor d^3/(100\log d)\right\rfloor,\qquad
 b=\lceil10d\log d\rceil,\qquad A_M(z)=M^{-1}\sum_{j=0}^{M-1}z^j .
\]
For each root \(\gamma=r\omega\) of \(P\), where \(r>0\) and \(|\omega|=1\), define
\[
 K_\gamma(X)=
 \left(\frac{A_M(X/\omega)A_M(\omega/X)}
 {A_M(r)A_M(r^{-1})}\right)^b,\qquad
 V=1-\prod_\gamma(1-K_\gamma),\qquad Y_{\mathbb R}=X^s V.
\]
At \(X=\gamma\) the corresponding \(K_\gamma\) is one.
On the circle its numerator inside the power is \(|A_M(X/\omega)|^2\le1\), and the denominator is at least one by Cauchy–Schwarz on the lists \(r^{j/2},r^{-j/2}\).
Conjugating coefficients or replacing \(X\) by \(1/X\) permutes the factors by \(\gamma\mapsto\bar\gamma\).
In particular \(V\) has real coefficients and \(V(1/X)=V(X)\).
Its exponents have absolute values at most \(db(M-1)<s\) for sufficiently large \(d\).
Since \(V(\gamma)=1\) at each root, \(Y_{\mathbb R}-X^s\) vanishes on the full set of distinct roots of \(P\).
Division by \(P\) gives \(J\) of degree at most \(2s-d\).
Reversing the product \(PJ\) at nominal degree \(2s\) and using reciprocity gives \(J(X)=X^{2s-d}J(1/X)\).

We have \(0\le V\le1\) and \(V^2\le V\le\sum_\gamma K_\gamma\) on the circle.
Integrating monomials in the [full-circle convention of Sha23, top of p. 97](../audits/literature/Sha23/readme.md#fourier-scope) gives \(\int |A_M(X/\omega)|^2\,d\nu=1/M\).
Since \(0\le K_\gamma\le|A_M(X/\omega)|^2\) there, the same orthogonality gives \(\|Y_{\mathbb R}\|_2^2=\int V^2\,d\nu\le d/M\).

Let \(E\) be the union of the arcs of angular radius \(2\pi/M\) about the directions \(\omega\).
For \(0<|\theta|\le\pi\) we have
\[
 |A_M(e^{i\theta})|\le\frac{\pi}{M|\theta|},\qquad
 |e^{i\theta}-r|\ge |\theta|/\pi\quad(r>0).
\]
The first bound follows by summing the progression and using \(|1-e^{i\theta}|\ge2|\theta|/\pi\).
For the second, minimization on the nonnegative real ray gives \(|\sin\theta|\) through angle \(\pi/2\) and one thereafter.
Outside \(E\) it follows that
\[
 |Y_{\mathbb R}/P|\le d\,4^{-b}(M/2)^d\le e^{-d\log d}
\]
for sufficiently large \(d\).
Put \(\delta=\nu(E)\le2d/M\).
To bound \(\int_E\log^+(1/|P|)\), sum the positive logarithms of the reciprocal linear factors.
Each contributes at most \(\delta\log(1/\delta)+\delta\).
Indeed the angular bound gives the decreasing majorant \(\log(\pi/|\theta|)\), whose integral on a set of mass \(\delta\) is largest on the centered arc of that mass.
Moving the portion outside that arc into its missing portion only increases the integral.
Consequently
\[
 \begin{aligned}
 0\le h_2(Y_{\mathbb R},P)-\mu
 &=\tfrac12\int\log(1+|Y_{\mathbb R}/P|^2)\,d\nu\\
 &\le \tfrac12 e^{-2d\log d}+\tfrac12\nu(E)\log2
                  +O(d^2\log M/M).
 \end{aligned}
\]
This proves (2), including the determinant estimate by the single-embedding comparison.

<a id="roots"></a>
## The degree-ten polynomial and its substitutions

We have \(P_0(1)=-1,\ P_0(-1)=1\) and
\[
 P_0(t)=t^5 f(t+t^{-1}),\qquad f(x)=x^5+x^4-5x^3-5x^2+4x+3 .
\]
Modulo two, \(f\) has no root and has remainder \(x\) on division by \(x^2+x+1\).
A reducible quintic over that field would have a factor of degree one or two.
Thus \(f\) is irreducible over \(\mathbb Q\) by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), since a monic integer polynomial factors over the rationals only if it factors into monic integer polynomials.

For exact isolations put
\[
 D(m)=m^5+10^3m^4-5\cdot10^6m^3-5\cdot10^9m^2+4\cdot10^{12}m+3\cdot10^{15}
     =10^{15}f(m/1000).
\]
Direct substitution gives
\[
 \begin{array}{r|r|r}
 m&D(m)&D(m+1)\\ \hline
 -1887&-2329782897207&3624878001824\\
 -1469&381372242651&-2695950189568\\
 -585&-1512925490625&2992305176576\\
 913&8136227356793&-2985003374176\\
 2026&-16595193382624&23153229199907
 \end{array}
\]
Thus the five increasing roots \(x_i\) lie one each in the indicated open intervals \((m/1000,(m+1)/1000)\).
The field generated by \(x_5\) has degree five and every embedding is real.
The element \(x_5^2-4\) has negative images at the first four embeddings, so it cannot be a square in \(\mathbb Q(x_5)\).
Adjoining the root \(\alpha>1\) of \(t^2-x_5 t+1\) therefore gives degree ten over \(\mathbb Q\).
Here and below the degree product follows by multiplying bases in the two successive extensions.
This proves irreducibility of \(P_0\).
Its other roots are \(\alpha^{-1}\) and four inverse pairs \(\beta_i,\bar\beta_i\) with \(\beta_i+\bar\beta_i=x_i\) for \(1\le i\le4\).
The inequalities \(11/10+10/11<2026/1000\) and \(2027/1000<2+1/2\) give \(11/10<\alpha<2\).

Let \(K=\mathbb Q(\alpha)\).
If \(t^p-\alpha\) has a proper monic factor of degree \(j\) in \(K[t]\), \(0<j<p\), the product \(w\in K\) of its roots satisfies \(w^p=\alpha^j\).
Integers \(a,c\) with \(aj+cp=1\) give \((w^a\alpha^c)^p=\alpha\).
Any such \(p\)-th root in \(K\) has degree at most ten and is a root of the monic integer polynomial \(P_0(X^p)\).
Its monic minimal polynomial is integral by the same primitive product argument.
All its conjugates have modulus at most two, so each coefficient of the minimal polynomial is bounded by \(3^{10}\) by expanding the product.
There are only finitely many possible roots, and one root cannot give \(\alpha\) at two different positive powers since \(\alpha>1\).
Thus \(t^p-\alpha\) is irreducible over \(K\) for all sufficiently large primes.
Adjoining one root gives absolute degree \(10p\), proving irreducibility in (3).
The power map \(X\mapsto X^p\) preserves probability arclength by subdivision into \(p\) equal arcs, so \(m(P)=m(P_0)=\log\alpha<1\).
The roots of \(P\) above any one root of \(P_0\) coalesce after taking the \(p\)-th power.

<a id="symmetry"></a>
## A symmetric real lift with two short intervals of coefficients

Reciprocity gives \(H(1/t)=H(t)\), and \(P_0(-1)=1\) gives \(H(-1)=-1\).
The rational function
\[
 B(t)=\frac{H(t)-H(-1)}{1+t}
\]
has a removable singularity at \(-1\) and tends to zero at infinity.
At every root \(r\) of \(P_0\) its simple pole has residue \(b_r\), since \(r\ne-1\).
Subtracting \(\sum_r b_r/(t-r)\) thus leaves a polynomial tending to zero at infinity, hence zero.
Moreover
\[
 B(1/t)=\frac{t(H(t)-H(-1))}{1+t},\qquad
 H(t)=H(-1)+B(t)+B(1/t).                                             \tag{10}
\]
In (4) the sums combine conjugate terms, so \(G_n\) is real as well as invariant under inversion.
Finite geometric sums give the rational identity
\[
 B(t)-B_n(t)=
       \sum_{|r|\ge1}\frac{b_r(t/r)^{n+1}}{t-r}
          +\sum_{|r|<1}\frac{b_r(r/t)^n}{t-r}.                       \tag{11}
\]
The exponents \(n+1\) and \(n\) come from truncating the nonnegative powers through \(n\) and the negative powers through \(-n\), respectively.
No convergence of a boundary Taylor series is used.

Writing \(D_0=t^{-5}P_0(t)\), we have \(D_0H=1\) and \(D_0(1/t)=D_0(t)\).
By (10), \(1-D_0 G_n\) is \(D_0(B-B_n)\) plus its reflection.
Each \(P_0(t)/(t-r)\) is a fixed polynomial of degree nine.
Thus (11) gives support in
\[
             [-n-5,-n+4]\ \cup\ [n-4,n+5]
\]
with uniformly bounded coefficients, since \(|r^{-n-1}|\le1\) in the first sum and \(|r^n|\le1\) in the second.
Substitution and multiplication by \(X^s\) put both intervals in \([0,2s]\).
The bounded coefficient sum of \(Y(G_n)\) and the fixed coefficient sum of \(P_0\) bound \(h_2\) above by a constant.
This proves the asserted real determinant bound, and the same bounds with (9) give the last assertion of (5).

<a id="cell"></a>
## The coefficient choices in the original window

In the notation of [C1025 v4, (1)–(2)](Yin_C_G1025_v4.md#statement) take \(a=b=d+1\) and free interval length \(L\).
The polynomial
\[
 F=P+X^a\bigl(Y(G_n)-X^s\bigr)+X^{a+L}P
\]
is a real multiple of \(P\) of length \(a+L+b\) with both prescribed blocks equal to \(P\) in ascending order.
We have \(a+b\le L/d^2\) for large \(d\).
At threshold \(d^2\) the [divisibility conclusion of C986 v25](Yin_C_G0986_v25.md#statement) forces the common cyclotomic factor to be one, since \(P\) itself has degree below \(L\) and bounded Euclidean norm.
Use the integral reference solution \(P+X^{a+L}P\).
The shifts \(X^iP\) for \(0\le i<L-d\) form an integral basis of the middle multiples by monic division, with norms within the bound in [C1025 v4](Yin_C_G1025_v4.md#basis).

The coordinates to be rounded are precisely those of \(-X^{pn}G_n(X^p)\) in length \(2pn+1\).
Negation exchanges the two rounding directions, and all coordinates outside the positions \(p(n+j)\), \(-n\le j\le n\), are integral zeros.
This gives exactly \(\mathcal C_n\) upon restoring the sign and undoing the shift.
The numerator is recovered by adding \(X^s\) to the middle polynomial.
All these choices retain the prescribed Taylor tail.
Each coefficient of \(G_n\) is uniformly bounded by (4), so even after arbitrary such rounding the absolute coefficient sum of the numerator is \(O(n+1)\).

<a id="oscillation"></a>
## Values forced near the first coefficient

For \(1\le j\le n\), (4) gives
\[
 [t^{-j}]G_n=[t^j]G_n
   =-\sum_{|r|\ge1} b_r r^{-j-1}+b_{\alpha^{-1}}\alpha^{-(j-1)} .
\]
Pass along any subsequence on which the four phases \(\beta_a^{-n-1}\) converge to \(w_a\), \(1\le a\le4\).
The phases have convergent subsequences by compactness.
For every fixed \(i\ge0\), taking \(j=n-i\) gives
\[
 \lim [t^i]\,(t^n G_n)
    =f_i^*=-2\operatorname{Re}\sum_{a=1}^4 b_{\beta_a}w_a\beta_a^i.
                                                                         \tag{12}
\]
The two real root contributions tend to zero.
On every infinite arithmetic progression of indices \(i\) the values in (12) are dense in \([-A,A]\), where
\[
 A=2\sum_{a=1}^4 |b_{\beta_a}|
   =2\sum_{a=1}^4\frac1{|1+\beta_a|\,|P_0'(\beta_a)|}.
\]

For the independence step use the [argument of C345 v674](Yin_C_G0345_v674.md#discrepancy) on the fixed Salem polynomial \(P_0\).
If \(\prod_a\beta_a^{m_a}\) is a root of unity for integers \(m_a\), send any one \(\beta_a\) to \(\alpha\) by an automorphism of the splitting field.
The [characteristic zero splitting field facts of Mil22, 2022 edition, Theorem 3.10 and Remark 3.14, pp. 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field) apply to the splitting field of the irreducible polynomial \(P_0\) over \(\mathbb Q\).
We use the inspected statements about the conjugate orbit, with the original proofs outside that inspection.
Only the omitted inverse of that \(\beta_a\) can map to \(\alpha^{-1}\).
Taking absolute values gives \(\alpha^{m_a}=1\), hence every \(m_a=0\).

For indices \(i=i_0+hj\) with \(h>0\), the average of each nonconstant monomial character on \((\beta_a^i)_a\) tends to zero by the finite geometric sum with ratio \((\prod_a\beta_a^{m_a})^h\ne1\).
Thus the averages of any finite trigonometric polynomial tend to its constant coefficient.
If an open box centered at \((z_a)_a\) were missed, use the product over \(a\) of \(\left|(1+\bar z_a y_a)/2\right|^{2m}\) at \((y_a)_a\) on the four circles.
Outside the box this product is at most \(\delta^m\) for some \(\delta<1\).
Its constant coefficient is at least \((2m+1)^{-4}\), since in each factor the squared binomial weights sum to \(\binom{2m}{m}/4^m\), at least \(1/(2m+1)\) by maximality of the central binomial coefficient.
For large fixed \(m\) this contradicts the limiting average.
Density on every progression follows, and the sum of the four independent real parts has the stated interval as its range on the full torus.

For the first pair,
\[
 |1+\beta_1|=\sqrt{2+x_1}<338/1000,\qquad
 |P_0'(\beta_1)|=\sqrt{4-x_1^2}\prod_{a=2}^5(x_a-x_1).
\]
The derivative identity follows by differentiating \(t^5f(t+t^{-1})\) at a root.
The isolations above give
\[
 |P_0'(\beta_1)|
 <\frac{666}{1000}\frac{419}{1000}\frac{1303}{1000}
          \frac{2801}{1000}\frac{3914}{1000}<\frac{41}{10}.
\]
Indeed \(4-(1886/1000)^2<(666/1000)^2\) and \(114/1000<(338/1000)^2\).
Consequently \(A>2/((338/1000)(41/10))>1\).

<a id="periodicity"></a>
## A bounded determinant would force eventual periodicity

Suppose along a subsequence some \(\widehat G\in\mathcal C_n\) gives bounded \(Q_N(Y(\widehat G),P)/\ell\).
Use (9) over the rationals, and put \(I(W)=\int\log^+|W|\,d\nu\) at the given coefficients.
On the circle (4) gives
\[
 X^{pn}\widehat G(X^p)=X^s/P-Y(\widehat G)/P .
\]
Thus
\[
 I(\widehat G)\le\log2+I(1/P_0)+h(Y(\widehat G),P)-\mu=O(1).
\]
Here \(I(1/P_0)\) is fixed and finite, including at the logarithmic singularities.
For \(Z_n(t)=t^n\widehat G(t)\) this bounds the joint height of \((Z_n,1)\), since \(Z_n\) is an integer polynomial.

Apply [C904 v284, (2)](Yin_C_G0904_v284.md#statement) over \(\mathbb Q\) to this pair when \(Z_n\ne0\).
We obtain \(Z_n V_n=U_n\) with a bounded total number of terms and bounded joint projective coefficient height.
Multiplying both Laurent polynomials by the same monomial puts \(V_n\) at order zero and \(U_n\) at nonnegative order.
Clearing denominators and dividing out joint content gives integer polynomials with uniformly bounded coefficients, since their projective height then equals the logarithm of the maximum coefficient modulus.
For \(Z_n=0\) use \(U_n=0,\ V_n=1\).

After taking the phase subsequence in (12), take a further diagonal subsequence with every fixed coefficient of \(U_n,V_n,Z_n\) eventually constant.
This is possible since all three coefficient lists take values in fixed finite sets.
The limits \(U,V\) are polynomials because of their bounded numbers of terms, and \(V(0)\ne0\).
The limit series \(Z\) satisfies \(ZV=U\) by taking each coefficient in the product.
If \(U=0\), then \(Z=0\).
Otherwise, past \(\deg U\) its next coefficient is determined by the previous \(\deg V\) coefficients.
There are only finitely many such lists, so the sequence is eventually periodic, including the case of constant \(V\) when the tail vanishes.

Rounding gives \(|[t^i]Z-f_i^*|\le1\) for all \(i\).
On any one residue class of the eventual period this forces all sufficiently late values in (12) into an interval of length two, impossible since \(2A>2\).
This contradiction proves (5) uniformly over the entire prescribed set of choices.

<a id="unit"></a>
## A unit prescribed by the low block

We have \(26/1000<v_0<27/1000\) and \(\alpha v_0<1\).
Every neutral root \(\beta_a\) satisfies \(|v(\beta_a)|=2-x_a>1\).
Hence \(\log_\alpha v_0\) is irrational, since a relation \(v_0^m=\alpha^j\) with \(m>0\) would give incompatible moduli after sending \(\alpha\) to \(\beta_1\).
Apply the one-dimensional case of the geometric sum and box argument above to the powers of \(\exp(2\pi i\log_\alpha v_0)\).
This gives density of the fractional parts of \(k\log_\alpha v_0\) in every tail.
As \(1<2^{1/11}<11/10<\alpha\), this proves existence in (6).

In the quotient by \(P\), both \(t=X^p\) and \(t-1\) are units, the latter by \(P_0(1)=-1\) and division of \(P_0(t)-P_0(1)\) by \(t-1\).
The product of \(S_k(X^p)\) over the roots of \(P\) has modulus one, since each root of \(P_0\) occurs \(p\) times in this substitution and \(|P_0(0)|=|P_0(1)|=1\).
The modulus at a root over \(\beta_1\) is greater than one, excluding every signed monomial.

Use the actual block lengths \(a=(2k+1)p,\ b=d+1,\ L=d^5+1\).
For a middle list \(Y\) of length \(L\) put
\[
           F=-(X^p-1)^{2k}+X^aY+X^{a+L}P .
\]
The low block has degree \(2kp<a\) and the high block is a copy of \(P\).
The latter contributes zero to the remainder.
Divisibility of \(F\) by \(P\) is exactly the prescribed condition on \(Y\), since \(X^{-a}(X^p-1)^{2k}=S_k(t)\).
We have \(a+b\le L/d^2\) for large \(p\) by \(k\le\log p\).
The absolute coefficient sum of the low block is \(4^k\).
In \(\mathbb Z[t]/(P_0)\), multiplication by \(t^{-1}\) and by \(v(t)\) has fixed integral matrices in the basis through degree nine.
Applying the first \(k+1\) times and the second \(k\) times to one bounds the absolute coefficient sum of the remainder by \(\exp(O(k))\).
Substituting \(X^p\) gives the unique integer remainder of degree below \(d\) with the required polynomial cost.

<a id="interpolation"></a>
## Real interpolation of the unit

Put \(E_r(t)=P_0(t)/((t-r)P_0'(r))\) for \(P_0(r)=0\), so \(E_r\) is one at \(r\) and zero at the other nine roots.
Use
\[
 Y_{\mathbb R}(X)=
 \sum_{r=\alpha,\alpha^{-1}}S_k(r) E_r(t)
  +\sum_{|r|=1} S_k(r) E_r(t)
                      \left(\frac{1+\bar r t}{2}\right)^{k^4},
 \qquad t=X^p .
\]
This polynomial is real by conjugate pairing, has the required values and has degree at most \(p(9+k^4)\le\ell\).
Each binomial power has absolute coefficient sum one.
At the two real roots the target values are bounded by \(\alpha(\alpha v_0)^k\), and at the other roots by \(4^k\).
Thus the absolute coefficient sum is \(\exp(O(k))\).

In the circle variable \(t\), remove arcs of angular radius \(20 k^{-3/2}\) about the eight neutral roots.
At angular distance \(|\theta|\le\pi\) from such a root,
\[
 |(1+e^{i\theta})/2|^{k^4}
 \le\exp(-k^4\theta^2/(2\pi^2))
\]
by squaring the modulus and using \(|\sin(\theta/2)|\ge|\theta|/\pi\).
On the complement the eight terms with neutral nodes are \(O(4^k e^{-200k/\pi^2})\), since each \(E_r\) is fixed.
Thus \(Y_{\mathbb R}\) is exponentially small in \(k\) while \(|P_0(t)|\gg k^{-12}\) by the eight angular distances and the fixed distances of the real roots.
On the removed arcs the integral of \(\log^+|Y_{\mathbb R}|\) is \(O(k^{-1/2})\).
The integral there of \(\log^+(1/|P_0|)\) is \(O(k^{-3/2}\log k)\) by the same centered arc estimate as in (2).
On these arcs we use
\[
 \tfrac12\log(1+|Y_{\mathbb R}/P|^2)
       \le\tfrac12\log2+\log^+|Y_{\mathbb R}|+\log^+(1/|P|).
\]
Integrating, using the small ratio elsewhere and applying the single-embedding upper bound proves (7).

<a id="descent"></a>
## Keeping the prescribed residue in rational rows

Suppose along a subsequence in (6) that integral lifts \(Y\) of arbitrary degrees satisfy \(T(Y,P)\le H_0\) for one constant \(H_0\).
Use [C904 v284, (1)–(2)](Yin_C_G0904_v284.md#statement) for the nonzero pair \(Y,P\) over its number field.
After a common monomial shift we have polynomials \(U,V\) with
\[
                  YV=PU,\qquad
 \#\operatorname{supp}U+\#\operatorname{supp}V\le m_0,\qquad
                  h_{\rm coeff}(U,V)\le B_0                           \tag{13}
\]
for constants \(m_0,B_0\) depending only on \(H_0\).
Here \(h_{\rm coeff}\) is the joint projective coefficient height of that result.
All roots of \(P\) are simple and \(Y\) is nonzero at each, so \(P\mid V\) even if \(P\) splits over the coefficient field.
Let \(r\ge1\) be maximal with \(P^r\mid V\).
This is the minimum order over all roots of \(P\).
It is less than \(m_0\), since a nonzero polynomial with \(m\) terms has order at most \(m-1\) at any nonzero point.
Indeed the first \(m\) evaluations using powers \(0,\ldots,m-1\) of \(X\,d/dX\) would otherwise annihilate the coefficient vector multiplied by the corresponding nonzero monomial values.
The matrix of powers of the distinct exponents is invertible by polynomial interpolation.

The conditions we retain from (13) on the joint vector are
\[
          P^r\mid V,\qquad P^{r+1}\mid PU-S_k(X^p)V,\qquad
          P^{r+1}\nmid V.                                              \tag{14}
\]
The second follows from \((Y-S_k(X^p))V\) and uses Laurent divisibility.
Multiplication by a fixed monomial clearing negative exponents leaves the divisibilities unchanged.
At fixed supports the first two conditions are rational linear equations in the joint coefficients, by polynomial division.
The third excludes a rational linear subspace.

Apply [C904 v309, (5)–(6)](Yin_C_G0904_v309.md#descent) to the concatenated vector of length \(m\le m_0\) in a finite Galois extension containing the coefficients.
The [place convention of C904 v313](Yin_C_G0904_v313.md#places) preserves the projective height in (13) upon extension.
If the conjugate row rank is \(b\), the pivot argument gives primitive integer rows spanning the same space over the extension, each of logarithmic absolute coefficient sum at most
\[
                   \log m+b B_0+\log(b!).
\]
The bound is uniform for \(1\le b\le m\le m_0\), even as the field and the rank change.
Every conjugate row satisfies the first two conditions of (14), hence so does each integer row.
Some integer row also satisfies the last condition, since otherwise their entire span would violate it, including the original vector.
Use this row as \((U,V)\) from now on.
The subsequent argument uses (14) and the uniform bounds for this integer row.
It requires no identity \(YV=PU\) for the new row.

<a id="patterns"></a>
## Reduction to fixed polynomials in the original degree

Write
\[
 U(X)=\sum_{j=0}^{p-1} X^j U_j(X^p),\qquad
 V(X)=\sum_{j=0}^{p-1} X^j V_j(X^p).
\]
This decomposition is unique also for Laurent polynomials by division of exponents with remainder.
Multiplication by \(P_0(X^p)\) or \(S_k(X^p)\) respects every summand, so divisibility by each power of \(P\) is tested separately by the corresponding power of \(P_0\).
Choose \(j\) with \(P_0^{r+1}\nmid V_j\).
We have \(P_0^r\mid V_j\) and \(P_0^{r+1}\mid P_0 U_j-S_k V_j\).
Hence \(P_0^r\mid P_0 U_j\), so \(P_0^{r-1}\mid U_j\).
Cancelling \(P_0^r\) in the congruence gives
\[
  U_j/P_0^{r-1}\equiv S_k(t)\cdot(V_j/P_0^r)\pmod{P_0}.
\]
The polynomials are now rational and \(P_0\) is irreducible.
Consequently
\[
 \frac{(U_j/P_0^{r-1})(\alpha)}{(V_j/P_0^r)(\alpha)}
       =\alpha^{-k-1}v_0^k\ne0 .                                      \tag{15}
\]
The denominator is nonzero because \(P_0\nmid V_j/P_0^r\).
This also proves that the power of \(P_0\) removed from \(U_j\) is exact.

We explain why the possibly very large degrees in (15) cause no loss.
Pass to a further subsequence with \(r\) fixed, and for each of \(U_j,V_j\) fix the term count and the ordered list of nonzero integer coefficients.
The term counts remain bounded by \(m_0\) because the integer rows use only the original positions, and their coefficient bound gives finitely many such lists.
For each successive exponent difference pass to a subsequence on which it is constant or tends to infinity.
Grouping consecutive terms with constant differences writes each polynomial as
\[
                       \sum_i t^{a_i}D_i(t)
\]
with fixed nonzero integer polynomials \(D_i\), exponents in increasing order and successive gaps tending to infinity.
If the sum vanishes at \(\alpha\) along the sequence, every \(D_i(\alpha)\) vanishes.
Otherwise division by \(\alpha^{a_i}\) for the last nonzero value leaves that value in the limit, because \(\alpha>1\).
By irreducibility each fixed polynomial is then divisible by \(P_0\).
Division of the whole sum by \(P_0\) therefore preserves this representation with the same shifts and fixed polynomial quotients.
Iteration handles all \(r-1\) or \(r\) divisions in (15).
At the resulting nonzero evaluation the last nonvanishing term again dominates.
Thus (15) equals \(c\alpha^{m_k}(1+o(1))\) with a fixed \(c\in K^\times\) and integers \(m_k\).

Multiplication by \(\alpha^{k+1-\lfloor k\log_\alpha v_0\rfloor}\) now gives a sequence converging to \(2^{1/11}\) by (6).
The resulting integer exponent of \(\alpha\) beside \(c\) is bounded since the limit is positive and finite.
On a subsequence it is constant, forcing \(2^{1/11}\in K\).
This is impossible since multiplication by that element on the ten-dimensional rational space \(K\) would have rational determinant \(a\) satisfying \(a^{11}=2^{10}\), contrary to the exponent of two in a rational number.
This proves the first assertion of (8), and (9) gives the second.

<a id="limits"></a>
## Scope of the obstruction

In (2) the real logarithmic determinant divided by \(\ell\) tends to zero if the input measures tend to zero.
The [integral criterion of C904 v343](Yin_C_G0904_v343.md#records) still requires a simultaneous choice at the prescribed tail.
In fact [C904 v343, (8)](Yin_C_G0904_v343.md#statement) forces \(Q_N/\ell\) to diverge for any integral monomial lifts along such a sequence, since a bounded subsequence would bound \(\mu\) away from zero.
In (5) the obstruction concerns a particular real lift, its shift basis and its floor and ceiling choices over the rational integers.
The uniform cost of \(X^s\) shows that the same monomial remainder allows other integral choices.
In (8) the obstruction covers all algebraic integer lifts of a different unit remainder.
Both examples use substitutions of a single polynomial of fixed positive measure, and taking a power can decrease the degree.
A construction for the monomial remainder on shrinking strict records remains open.

## Assessment history

### Decision three-remainders-and-rounding

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:18 |
| status | proved |
| reason | I accept (2) and (5) through (8) after R3283 and R3285. The first lift also has the required reflection. The floor and ceiling obstruction uses (4), a different real lift for the same monomial. The infimum in (8) permits all number fields but uses a different remainder, with the denominator fixed. Both tests of failure have fixed positive measure. I checked the disjoint increments and the cover of the integer boxes in the current C147 v203. The two reviews verify that input directly. Its earlier digest in R1480 remains unmatched. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v6](#statement) | Real completion for arbitrary inputs in the stated class, a cell of roundings of a monomial completion and all integral lifts of selected nonmonomial units. |
| argument | [Tail and height](#costs) | Fixed Taylor coefficients and comparison of the normalized determinant with joint height. |
| argument | [Real lift](#peaks) | Positive construction of the required length and the logarithmic error. |
| argument | [Prime substitutions](#roots) | Salem root data and irreducibility for large primes. |
| argument | [Second lift](#symmetry) | Partial fractions and bounds for the second real monomial completion. |
| argument | [The rounding basis](#cell) | The precise window and the admissible choices in the shift coordinates. |
| argument | [Leading coefficients](#oscillation) | Conjugate phases and two opposite ranges on every arithmetic progression. |
| argument | [Integral obstruction](#periodicity) | Sparse presentation and periodicity of an initial limiting sequence of rounded coefficients. |
| argument | [Another unit](#unit) | Nonmonomial remainders with a polynomial coefficient bound. |
| argument | [Values on the roots](#interpolation) | Real lifts prescribing the selected unit values. |
| argument | [Number fields](#descent) | Rational presentation of bounded complexity when any simultaneous integral lift is cheap. |
| argument | [Restriction at the real root](#patterns) | Limit contradiction using the selected rescaled value. |
| argument | [Scope](#limits) | Quantifiers and the remaining strict record question. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Normalizations at finite and infinite places and field extension. |
| dependency | [C904 v343](Yin_C_G0904_v343.md#statement) | Quantitative determinant inequalities and their application to monomial lifts. |
| dependency | [C904 v343](Yin_C_G0904_v343.md#tail) | Formal terminal diagonals. |
| dependency | [C904 v343](Yin_C_G0904_v343.md#upper) | Upper comparison for the given complex coefficients. |
| dependency | [C904 v338](Yin_C_G0904_v338.md#compression) | Analytic normalization. |
| dependency | [C904 v343](Yin_C_G0904_v343.md#records) | Small cost criterion on strict records. |
| dependency | [C1025 v4](Yin_C_G1025_v4.md#statement) | Earlier polynomial comparison for two end blocks. |
| dependency | [C1025 v4](Yin_C_G1025_v4.md#basis) | Small coefficient basis. |
| dependency | [C986 v25](Yin_C_G0986_v25.md#statement) | Auxiliary polynomial with a common cyclotomic factor. |
| dependency | [C345 v674](Yin_C_G0345_v674.md#discrepancy) | Salem conjugate argument. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Bounded sparse presentations over the original fields. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#descent) | Descent of fixed length presentations. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Leading coefficient in total measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula at the circle. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant convention. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Orthogonality on the full circle. |
| dependency | [../audits/literature/McM02/Yin_U002.md](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum) | Polynomial in the first table entry. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors of a monic polynomial. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity on roots of the fixed irreducible polynomial. |
| support | [C147 v203](Yin_C_G0147_v203.md#shifts) | Direct check of the disjoint sets and the covering estimate. |
| support | [R1480](../audits/reviews/Yin_R_G1480_v1.md#finding) | Earlier comparison with a historical digest. |
| review | [R3283](../audits/reviews/Yin_R_G3283_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3285](../audits/reviews/Yin_R_G3285_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-three-remainders-and-rounding)
