---
author: Yin
---

# Uniform lower bounds for equations of two modular units at prime level

<a id="origin"></a>
## Using one cusp of the pair

For [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract) I tested the [two modular functions](../strategies/Yin_S_G0077.md#mechanism) on 31 December 2026 UTC.
The [selection of a label](Yin_C_G1013_v4.md#statement) bounds the logarithm on the radius required by the [disk estimate](Yin_C_G1013_v5.md#statement).
For the full set of rational modular units the order matrix has a smaller singular value on constants.
One can first choose an integral combination of the two functions that avoids concentration on this eigenspace and still satisfies the support restriction for the selection.
I also allow arbitrary complex rescalings of the functions.
This requires a modification of the disk estimate.

<a id="statement"></a>
## The products and the equations

Let \(p\ge5\) be prime,
\(G=\mathbb F_p^\times/\{\pm1\},\ n=(p-1)/2\).
Use \(d(a)\) for the least absolute value of an integer representative modulo \(p\), so that the labels of \(G\) are \(1,\ldots,n\).
Set
\[
  B_2(x)=x^2-x+1/6,\qquad
  S_s(\tau)=i q^{B_2(s/p)/2}(1-q^{s/p})
             \prod_{l\ge1}(1-q^{l+s/p})(1-q^{l-s/p}),
   \quad q^b=\exp(2\pi i b\tau),\quad \Im\tau>0 .
\]
For \(x\in\mathbb Z^G\) write \(S^x=\prod_s S_s^{x_s}\).
These are the Siegel functions and products in the [convention of Str23](../audits/literature/Str23/Yin_U001.md#units).
Take arbitrary linearly independent \(u,v\in\mathbb Z^G\), and any \(C,D\in\mathbb C^\times\).

For every nonzero \(P\in\mathbb Z[X^{\pm1},Y^{\pm1}]\) we have
\[
              \boxed{\quad P(C S^u,D S^v)=0
                   \quad\Longrightarrow\quad m(P)\ge c>0 .\quad}     \tag{1}
\]
The identity is an identity of functions and \(c\) is absolute.
The measure is total logarithmic Mahler measure, with natural logarithms, probability Haar measure on each circle and the full coefficient cost.
There is no bound on the number, sizes or common factors of the exponents.
I require no congruences on them.

There are two applications.

* If \(f,g\) are units of \(\mathcal O(Y^1(p))\) over \(\mathbb Q\) in the model with point \(\tau/p\), multiplicatively independent modulo constants, then every nonzero integral Laurent equation of \(C f,D g\) satisfies the same bound.
  For \(f,g\) themselves, allowing dependence but requiring at least one nonconstant function, every primitive irreducible equation has measure zero or at least an absolute positive constant.
* For \(p\equiv1\bmod4\) use the [derivative ratios](Yin_C_G1013_v1.md#statement)
  \(H_s=\wp'(ksP_*)/\wp'(sP_*)\) with \(k^2=-1\bmod p\) and a marked point \(P_*\) of order \(p\).
  Use one representative from each pair \(s,ks\) in \(G\), forming \(T\).
  For independent \(u,v\in\mathbb Z^T\), every nonzero integral Laurent equation of \(C H^u,D H^v\) has measure at least an absolute positive constant.
  Here \(H^x=\prod_{s\in T}H_s^{x_s}\).
  This assertion also has a direct proof from their expansions without the generation theorem.

<a id="orders"></a>
## Extreme coefficients and rescaling constants

We use [Den09, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the integral convention and logarithmic integrability, and the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
As in [the inside root calculation](Yin_C_G1013_v5.md#roots), a unimodular integral monomial change is a bijection on \((\mathbb C^\times)^2\) preserving the probability Haar integral on the torus.
Multiplying an equation by a Laurent monomial leaves that integral unchanged.
All changes of the pair below transport the equation by the inverse substitution.

Consider any presentation at zero of the form
\[
        f=\xi\,t^A\exp U(t),\qquad g=\eta\,t^B\exp V(t),               \tag{2}
\]
where \(\xi,\eta\ne0,\ A,B\in\mathbb Z\) are such that \((A,B)\ne(0,0)\), and \(U,V\) are holomorphic near zero with zero constant terms.
Suppose \(P(f,g)=0\) as germs on a punctured disk.
Put \(d_0=\gcd(A,B)>0\).
Choose \(r,u_0\in\mathbb Z\) with \(Ar+Bu_0=d_0\) and make the change
\[
        Z=X^{-B/d_0}Y^{A/d_0},\qquad W=X^r Y^{u_0}.
\]
It has determinant \(-1\).
Clear monomials to obtain \(Q(Z,W)=\sum_{l=0}^b a_l(Z) W^l\) with \(a_0 a_b\ne0\) and \(a_l\in\mathbb Z[Z]\).
Then \(W\) has order \(d_0\) and \(Z\) has limit \(Z_0=\xi^{-B/d_0}\eta^{A/d_0}\), so
\[
                a_0(Z_0)=0,\qquad
                |\log|Z_0||\le m(a_0)\le m(P).                     \tag{3}
\]
The second inequality follows by applying Jensen in \(W\) to the reversed polynomial and integrating in \(Z\).
It also holds for \(b=0\).
For the first inequality remove any initial power of \(Z\) in \(a_0\) and apply the one-variable formula to the result and its reversal, whose leading coefficients have modulus at least one.
Thus if \(m(P)<\log 2\), both extreme nonzero coefficients of \(a_0\) have modulus one.
In this case \(Z_0\) is an algebraic unit, since both it and its inverse satisfy monic integer equations.

Suppose that at a set of such presentations we have \(\xi=C\xi_a,\ \eta=D\eta_a\), where all \(\xi_a,\eta_a\) are roots of unity.
If the order vectors span the plane and \(m(P)<\log 2\), then \(C,D\) are algebraic units.
Indeed (3) gives two monomials in \(C,D\) with independent integer exponent vectors which are algebraic units after removing the roots of unity.
The adjugate matrix then gives nonzero integer powers of \(C,D\) with the same property.
A nonzero number is an algebraic unit if a positive power is one, by substituting the power into the two monic equations.
For closure under products, if \(\alpha,\beta\) satisfy monic integer equations, the finite list of products of powers below their respective degrees spans \(\mathbb Z[\alpha,\beta]\) over \(\mathbb Z\).
Multiplication by \(\alpha\beta\) acts on the list by an integer matrix, so \(\alpha\beta\) is one of its eigenvalues because the list includes \(1\).
Apply this also to the inverses.

<a id="disk"></a>
## A disk with algebraic unit constants

In (2) assume now that the leading constants are algebraic units, \(A>0\), and the coefficients of \(U,V\) are rational.
Let \(0<R<1\), with \(U,V\) holomorphic on \(|t|<R\).
Assume
\[
  M=\sup_{|t|<R}|\Re U(t)|<\infty,\qquad
  J(t)=A V(t)-B U(t)=c_jt^j+O(t^{j+1}),\qquad j\ge1,\quad c_j\ne0 .
\]
Then
\[
           \boxed{\quad m(P)\ge \frac{|c_j|}{4d_0}
                                 (R\exp(-M/A))^j .\quad}            \tag{4}
\]

First we may arrange \(|\xi|\le1\).
Indeed the minimal polynomial of \(\xi\) is monic integral and has constant term of modulus one by applying the [primitive product argument](../audits/literature/Hun74/readme.md#primitive-products) to monic equations for \(\xi\) and its inverse.
Some conjugate has modulus at most one by the product of the roots.
Map \(\mathbb Q(\xi)\) to the field of that conjugate and extend to \(\mathbb Q(\xi,\eta)\) by choosing a root of the transported minimal polynomial of \(\eta\) over \(\mathbb Q(\xi)\).
Existence of a complex root uses [Sha23, Theorem 6.33 and Corollary 6.34, p. 54](../audits/literature/Sha23/readme.md#polynomials).
The two maps are given by polynomial evaluation modulo the respective irreducible polynomials.
The Laurent series identity with integer \(P\) persists coefficient by coefficient since the remaining series have rational coefficients.
The transformed germs therefore satisfy the same analytic identity, and we use the transformed constants in (2) and (3).

Use [the inverse coordinate](Yin_C_G1013_v5.md#inverse)
\(s=t\exp(U(t)/A)\) on the disk of radius \(R'=R\exp(-M/A)\) in \(s\).
Write \(t(s)\) for its inverse there, \(H(s)=J(t(s))\).
The leading term of \(H\) is \(c_js^j\).
The [repetition count](Yin_C_G1013_v5.md#fibers) is unchanged because equality of two values cancels the leading constants.
Off a countable exceptional set of images the number of repetitions in this punctured disk is the order \(h\) of the rotations \(\omega^{A}=\omega^{B}=1,\ H(\omega s)=H(s)\).
In particular \(h\le d_0\).
We have
\[
 \begin{split}
 Z(s)&=Z_0\exp(H(s)/d_0),\\
 W(s)&=\xi^r\eta^{u_0}s^{d_0}\exp(u_0 H(s)/A).
 \end{split}
\]
On \(|Z(s)|=1\), putting \(\delta=\log|Z_0|\) gives \(\Re H=-d_0\delta\), hence
\[
       \log|W(s)|=(d_0/A)\log|\xi|+d_0\log|s|
                                \le d_0\log|s|<0 .                 \tag{5}
\]
Here the coefficient of \(\log|\eta|\) cancels and \(Ar+Bu_0=d_0\).

For \(0<\rho<R'\) let \(N_\rho(\zeta)\) sum \(\log(\rho/|s|)\) over the roots of \(Z(s)=\zeta\) inside \(|s|<\rho\) with multiplicity.
We ignore the center value and use probability Haar measure \(\lambda\) on the circle.
Since \(Z(s)\) is nonconstant, \(b\ge1\) and the [disk counting argument](Yin_C_G1013_v5.md#average) applies with (5).
More explicitly, distinct pairs \((Z,W)\) correspond to distinct pairs \((f,g)\).
Outside the countable set of first coordinates of exceptional images and critical values, and the zeros of \(a_0 a_b\), each \(W\) thus occurs at most \(h\) times and each parameter root is simple.
Inequality (5) and the reversed root formula give
\[
     d_0\int N_\rho\,d\lambda
      \le h\int \sum_{Q(\zeta,w)=0}\log^+(1/|w|)\,d\lambda(\zeta)
      =h\bigl(m(P)-m(a_0)\bigr).                                    \tag{6}
\]
We write \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).

The mean of the center term in Jensen's formula for \(Z(s)-\zeta\) is now \(\log^+|Z_0|\).
The integrability argument in the same disk calculation still works since \(Z\) is bounded on each smaller closed disk, and the inner mean of the logarithm in \(\zeta\) is nonnegative.
Using [Tao11, Theorem 1.7.15](../audits/literature/Tao11/Yin_U001.md#fubini) for both parts and the zero mean of \(\Re H\), we obtain
\[
 \begin{split}
       d_0\int N_\rho\,d\lambda
          &=\tfrac12\left(\int|d_0\delta+\Re H(\rho z)|\,d\lambda(z)
                                                  -d_0|\delta|\right)\\
          &\ge |c_j|\rho^j/4-d_0|\delta|/2 .
 \end{split}
\]
The bound follows by the [frequency \(j\) coefficient](Yin_C_G1013_v5.md#coefficient) since the added constant has zero coefficient there.
As \(|\delta|\le m(a_0)\) by (3), (6) in fact gives
\[
            |c_j|\rho^j/4
          \le h(m(P)-m(a_0))+d_0 m(a_0)/2
          \le d_0 m(P).
\]
Here \(m(P)\ge m(a_0)\ge0\) and \(h\le d_0\).
Letting \(\rho\) increase to \(R'\) proves (4).

<a id="matrix"></a>
## Orders of the Siegel products

For \(a\in G\) choose a matrix in \(\mathrm{SL}_2(\mathbb Z)\) with first row \((a,0)\bmod p\).
Indeed take a positive representative \(a\) and a second entry \(p\), and complete the row by Bézout's identity.
By [Str23, Lemma 2.13 and (1.4)](../audits/literature/Str23/Yin_U001.md#expansion), the transformed \(S^x\) on the upper half plane has the expansion
\[
  \xi_a\, t^{A_a(x)}
      \prod_{\substack{l\ge1\\p\nmid l}}(1-t^l)^{x_{l/a}},
 \qquad
 A_a(x)=\frac p2\sum_{s\in G} b(as)x_s,\qquad
 b(z)=B_2(d(z)/p),\qquad t=\exp(2\pi i\tau/p),                      \tag{7}
\]
where \(\xi_a\) is a root of unity depending also on \(x\).
Here \(l/a\) denotes a label in \(G\).
We use the transformation of the individual functions, so the formula is valid for all integer lists before imposing congruences.
The power of \(t\) is defined using \(\tau\).
A common replacement \(t=T_0^{12p}\) with \(T_0=\exp(2\pi i\tau/(12p^2))\) clears the denominators of the orders.
Indeed \(12p A_a(x)=\sum_s (6d(as)^2-6p d(as)+p^2)x_s\).
These expressions give meromorphic germs in \(T_0\) and a functional identity gives the same equation at each \(a\).

For every real array \(x\) let \(\bar x=n^{-1}\sum_s x_s\) and write \(\mathbf 1\) for the constant array.
Using unnormalized Euclidean norms on \(G\), we have
\[
        A(\mathbf 1)=-\frac{p-1}{24}\mathbf 1,\qquad
        \|A(x)\|_2\gg p^{3/2}\|x-\bar x\mathbf 1\|_2.                \tag{8}
\]
The two subspaces of constants and mean zero arrays are invariant, and the map \(A\) is invertible.
Here is the calculation, in comparison with the [order matrix for the derivative ratios](Yin_C_G1013_v1.md#matrix).

Use \(b\) on all of \(\mathbb F_p\), including \(b(0)=1/6\).
Since \(B_2(y)=B_2(1-y)\), the sum on this field can be evaluated at the representatives \(0,\ldots,p-1\).
The sums of the integers and their squares give \(\sum_z b(z)=1/(6p)\).
Removing \(b(0)\), halving and multiplying by \(p/2\) gives the first identity in (8).
Column sums equal row sums by symmetry, so mean zero arrays have mean zero images.
Writing \(\zeta=\exp(2\pi i/p)\), we have
\[
 b(z+1)+b(z-1)-2b(z)=2/p^2-(2/p)\mathbf 1_{\{0\}}(z),\qquad
 \widehat b(j)=\frac1p\sum_{z\in\mathbb F_p} b(z)\zeta^{-jz}
              =\frac{1}{2p^2\sin^2(\pi j/p)}\quad(j\ne0).
\]
The second formula follows by summing the first against \(\zeta^{-jz}/p\).
All coefficients are nonnegative, with \(\widehat b(0)=1/(6p^2)\), and they sum to \(b(0)=1/6\).

Suppose now that \(x\) has mean zero.
Extend it to an even array \(X\) on \(\mathbb F_p\) with \(X(0)=0\), and put \(V(u)=\sum_s X(s)\zeta^{us}\).
Then \(V(0)=0\) and \(\sum_u|V(u)|^2=2p\|x\|_2^2\) by character orthogonality.
Fourier inversion gives the even extension of the output, zero at the origin, as
\[
                       \frac p4\sum_{j\ne0}\widehat b(j)V(ja).
\]
Indeed each nonzero pair of residues contributes twice, and the omitted term contains \(V(0)=0\).
The terms for \(j=1,-1\) agree, and each map \(a\mapsto ja\) permutes the field.
The reverse triangle inequality therefore gives a lower bound for the norm of the extension of
\[
      \frac p4\left(4\widehat b(1)-\sum_{j\ne0}\widehat b(j)\right)
             \sqrt{2p}\,\|x\|_2
       \ \ge\ \frac p4(2/\pi^2-1/6)\sqrt{2p}\,\|x\|_2.
\]
The constant in parentheses on the right is positive.
Dividing by \(\sqrt2\) and using orthogonality of the images of the two subspaces proves (8) and invertibility.

<a id="selection"></a>
## Choice of the two rows

Assume \(m(P)<\log 2\) in (1), since otherwise there is already a fixed lower bound.
The columns \(A(u),A(v)\) are independent by (8), so the rows of orders in (7) span the plane even after clearing their denominators.
The [leading constant argument](#orders) shows that \(C,D\) are algebraic units.

Let \(w_s=(u_s,v_s)\) and put
\[
       m_*=\min_{L}\#\{s:w_s\notin L\},
\]
over lines through the origin.
Since the \(w_s\) span the plane, \(m_*\ge1\).
We choose a primitive integer row giving a nonzero combination \(x\) of \(u,v\) with
\[
       |\operatorname{supp}x|\le 2m_*,
       \qquad \|x-\bar x\mathbf 1\|_2^2\ge\tfrac12\|x\|_2^2.         \tag{9}
\]
If \(m_*\le n/2\), take a primitive row annihilating the line of a largest class of parallel nonzero \(w_s\).
This is a rational line.
The resulting support has exactly \(m_*\) entries and \(n|\bar x|^2\le(m_*/n)\|x\|_2^2\) by Cauchy–Schwarz.
If \(m_*>n/2\), take a primitive integer row annihilating the integral vector \(\sum_s w_s\), allowing any primitive row if that vector is zero.
The resulting \(x\) has mean zero.
The independence of \(u,v\) ensures \(x\ne0\) in both cases.
Complete the row to a unimodular matrix, writing \(z\) for the second combination of \(u,v\).
The two new leading constants at every cusp in (7) are still algebraic units.

Use the [logarithmic sum estimate of C1013 v4, (2)](Yin_C_G1013_v4.md#statement) for the vectors \((x_s,z_s)\).
The value of \(m_*\) is unchanged because the transformation permutes lines.
Take \(\mathcal A=\{a:A_a(x)\ne0\}\) and \(L_a\) the line of \((A_a(x),A_a(z))\) for each \(a\in\mathcal A\).
Thus the first index and the sum are
\[
 \begin{split}
 j_a&=\min\{1\le j\le n:A_a(x)z_{j/a}-A_a(z)x_{j/a}\ne0\},\\
 Z_a(x)&=\sum_{\substack{l\ge1\\p\nmid l}}|x_{l/a}|
                            \log\frac1{1-\exp(-l/j_a)} .
 \end{split}
\]
If needed, partition the support of \(x\) into two sets of size at most \(m_*\).
Apply the estimate to each restricted array, leaving the vectors and all \(j_a\) unchanged.
The sum of the two logarithmic sums is \(Z_a(x)\), so squaring costs at most a factor two on the sum of squares.
By (8) and (9),
\[
           \sum_{a\in\mathcal A}j_a^2 Z_a(x)^2
            \ll p^3\|x\|_2^2
            \ll \sum_{a\in\mathcal A}|A_a(x)|^2 .
\]
The right hand side is positive.
There is some \(a\in\mathcal A\) with
\[
                      j_a Z_a(x)\ll |A_a(x)|.                       \tag{10}
\]
We may negate the first row to obtain \(A_a(x)>0\).
This preserves the index, the sum and the measure of the transported equation.

<a id="comparison"></a>
## The coefficient on the selected disk

Fix this \(a\).
Put \(L=12p,\ A=L A_a(x)>0,\ B=L A_a(z)\), \(j=j_a\).
In the coordinate \(T_0\) the functions are of the form (2) with rational logarithm series
\[
  U(T_0)=-\sum_{\substack{l\ge1\\p\nmid l}} x_{l/a}
                         \sum_{r\ge1}\frac{T_0^{Llr}}{r},\qquad
  V(T_0)=-\sum_{\substack{l\ge1\\p\nmid l}} z_{l/a}
                         \sum_{r\ge1}\frac{T_0^{Llr}}{r}.
\]
Both converge absolutely and locally uniformly on the open unit disk by the geometric series.
In \(A V-B U\) all terms with \(l<j\) cancel, including all their multiples.
At degree \(Lj\) only \(l=j,\ r=1\) contributes, since \(j\le n<p\).
Thus the first nonzero coefficient is
\[
                         c_{Lj}=B x_{j/a}-A z_{j/a}
                                  \in d_0\mathbb Z\setminus\{0\} ,
               \qquad d_0=\gcd(A,B).
\]
On \(R=\exp(-1/(Lj))\) the sum of the absolute values for \(U\) is \(Z_a(x)\), so \(M\le Z_a(x)\) throughout this disk.
We have
\[
            Lj\bigl(\log(1/R)+M/A\bigr)
                  \le 1+j Z_a(x)/A_a(x)\ll 1.
\]
Using (4) with index \(Lj\) now proves (1).

<a id="applications"></a>
## The rational model and the derivative ratios

For units over \(\mathbb Q\) use [Str23, Theorem 4.8, p. 112](../audits/literature/Str23/Yin_U001.md#units) at [the recorded scope](../audits/literature/Str23/Yin_U001.md#scope).
With the first row convention of (7), every such unit is a rational constant times \(S^x\) for an integral list \(x\) satisfying the source congruences, uniquely.
Thus multiplicative independence modulo constants gives the two independent lists in (1), and the rational constants can be absorbed into the complex rescalings.

For the additional assertion on a dependent pair over \(\mathbb Q\), suppose at least one of the two functions is nonconstant.
The two lists have rank one.
A primitive integer row giving the zero list can be completed to a unimodular matrix, so in these coordinates the first function is a rational constant \(a/b\) in lowest terms, \(ab\ne0\), and the second is nonconstant.
The latter takes infinitely many values because it is a nonconstant holomorphic function on the connected upper half plane.
A Laurent equation evaluated at the first constant thus vanishes identically in the second variable.
After clearing monomials every coefficient in the second variable is divisible in \(\mathbb Z[X]\) by \(bX-a\), by the primitive product argument.
Primitivity and irreducibility leave only this binomial up to sign and monomials.
Its measure is \(\log\max(|a|,|b|)\), hence zero or at least \(\log 2\).
This use of rational constants concerns the original functions before any additional complex rescaling.

For the direct argument on \(H_s\) use the [cusp charts](Yin_C_G1013_v1.md#charts) and [local products](Yin_C_G1013_v1.md#products).
At each \(a\) the leading constant of \(H^x\) is a sign, and the order in \(t\) is
\[
              S_a^*(x)=\sum_{s\in T} x_s(d(ksa)-d(sa)).
\]
The two order columns for \(u,v\) are independent by [the order matrix estimate](Yin_C_G1013_v1.md#matrix).
Thus \(m(P)<\log 2\) again forces both rescalings to be algebraic units.
Take \(x,z,a,j\) from [C1013 v4, (10)](Yin_C_G1013_v4.md#selection), using \(S_a^*\) for the order denoted there by \(S_a\).
Write
\[
        (Ex)_s=-x_s,\quad (Ex)_{ks}=x_s\quad(s\in T),
                   \qquad (Jy)_s=4y_s-y_{s/2}\quad(s\in G).
\]
By the [two progression expansion](Yin_C_G1013_v2.md#products), the logarithm series for \(H^x\) after removing the leading term is
\[
             \sum_{\substack{l\ge1\\p\nmid l}} (JE x)_{l/a}
                         \sum_{r\ge1}t^{lr}/r .
\]
Indeed the reciprocal fourth power of the theta product gives \(4Ex\), and its numerator at twice the argument gives the negative shifted term.
Use the same formula for \(z\).
The comparison above applies with \(L=1,\ A=S_a^*(x)>0,\ B=S_a^*(z)\), the two arrays \(JE x,JE z\) in the logarithms and the opposite overall sign in both series.
The first coefficient is \(A(JE z)_{j/a}-B(JE x)_{j/a}\), a nonzero multiple of \(\gcd(A,B)\).
The selection gives \(j Z_a(JE x)\ll A\), so (4) proves the stated bound in this case as well.

<a id="limits"></a>
## Extent of the conclusion

The lower bounds are uniform for the whole integral equation, even when both lists have growing support and the curve map has large degree.
The proof of (1) uses the cusp expansions and the transformation law at the [verified statement level](../audits/literature/Str23/Yin_U001.md#scope).
The passage to every modular unit defined over the indicated rational model also uses the published generation theorem.
The argument does not assert generation of all complex modular units by these functions.
It supplies neither such an equation of small measure for an arbitrary one-variable polynomial nor a bound for an individual factor of a specialized equation.

## Assessment history

### Decision prime-level-units

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:29 |
| status | proved |
| reason | I adopt (1), the disk bound (4) and both applications after R3086 and R3087. I checked the treatment of the second leading constant using the measure of the extreme coefficient, the conjugation preserving the rational series, the distinct behavior of constant arrays, the support split and the cancellation of earlier divisors in degree Lj. I corrected the Sha23 theorem locator and limited the leading unit assertion to the cusps in (7) before this decision. Both reviewers checked the old and new digests and confirmed their findings. I use the Str23 transformation law and generation theorem at the recorded statement scope. The direct application to the derivative ratios only needs their explicit products. The result excludes the proposed small full equations for independent pairs, including arbitrary complex rescalings. It gives no bound for an individual factor after specialization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v6](#statement) | An absolute positive lower bound holds for every nonzero integral Laurent equation of two independent prime level Siegel products with arbitrary integral exponent lists and complex rescalings. This includes rational modular units on the indicated model and the products of the derivative ratios. The dependent rational case is covered for the primitive equation of a pair with a nonconstant member. |
| argument | [Leading constants](#orders) | Two order rows and the extreme coefficient test. |
| argument | [Local estimate](#disk) | Allowance for arbitrary algebraic units and control of the center term. |
| argument | [Bernoulli orders](#matrix) | The constant eigenvector and the quantitative bound on its orthogonal complement. |
| argument | [Integral combinations](#selection) | Choice of a first row with controlled support and mean. |
| argument | [First transverse term](#comparison) | Choice of radius, integrality and the lower bound. |
| argument | [Two classes of functions](#applications) | Generation over the rational model and the direct calculation for derivative ratios. |
| argument | [Scope](#limits) | Restrictions on the equation and the model. |
| dependency | [C1013 v4](Yin_C_G1013_v4.md#statement) | Uniform square sum with moving lines. |
| dependency | [C1013 v4](Yin_C_G1013_v4.md#selection) | Choice of label for the derivative ratios. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#statement) | Reference disk criterion. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#roots) | Unimodular coordinates and reversed root formula. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#inverse) | Inverse on the smaller disk. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#fibers) | Exact local repetition count. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#average) | Jensen average in the parameter. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#coefficient) | Recovery of the first frequency. |
| dependency | [Str23](../audits/literature/Str23/Yin_U001.md#units) | The published rational unit theorem. |
| dependency | [Str23](../audits/literature/Str23/Yin_U001.md#expansion) | Individual transformations and initial orders. |
| dependency | [Str23](../audits/literature/Str23/Yin_U001.md#scope) | Source scope and phase convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen at the origin. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product integration. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive polynomials. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Theorem 6.33 and Corollary 6.34. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#statement) | The derivative ratios. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#charts) | Cusp parameter and marked point. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#products) | Product expansions. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#matrix) | Independent order columns. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#products) | Logarithm arrays with two progressions. |
| support | [R3086](../audits/reviews/Yin_R_G3086_v1.md#clarified-inputs) | Verification after both clarifications. |
| support | [R3087](../audits/reviews/Yin_R_G3087_v1.md#clarified-inputs) | Verification of the final wording and its scope. |
| review | [R3086](../audits/reviews/Yin_R_G3086_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3087](../audits/reviews/Yin_R_G3087_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-prime-level-units)
