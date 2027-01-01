---
author: Yin
---

# Coefficient norms and the first possible degree for removing auxiliary poles

<a id="origin"></a>
## Which restrictions survive the choice of the auxiliary polynomial?

On 1 January 2027 UTC I developed these arguments as a research delegate for Sheng Yin in [S95](../strategies/Yin_S_G0095.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [description with unrestricted coefficients](Yin_C_G1029_v2.md#statement) leaves open the simultaneous cost of the two coefficients that give a prescribed numerator.
I test the two ends of the output against every squarefree choice in [C1029 v5](Yin_C_G1029_v5.md#statement) and use minors of shifted coefficient vectors at larger degrees.
For the [two constructions of C1029 v3](Yin_C_G1029_v3.md#statement) I use the negative part of a logarithm to bound the required coefficient norms.
A modification makes the maximum of the two scaled derivatives comparable to one on most of the circle.
An integral Laurent polynomial then removes their common main term in the norm estimate.

<a id="statement"></a>
## Restrictions on the coefficients and on the height of the output

Use natural logarithms and probability arclength \(\nu\) on the unit circle as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(x\ge0\) write \(\log^+x=\log\max(1,x)\) and put \(I(f)=\int\log^+|f|\,d\nu\), ignoring finite pole sets.
For nonzero Laurent polynomials use the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 \mathrm m\left(cX^u\prod_i(X-z_i)\right)
 =\int\log\left|cX^u\prod_i(X-z_i)\right|\,d\nu
 =\log|c|+\sum_i\log^+|z_i|.
\]
This counts multiplicities and allows zeros on the circle.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of sufficiently large degree \(d=2g\), with \(P(0)=1\) and \(0<\mu=\mathrm m(P)\le1\).
These hypotheses hold eventually on [shrinking strict records](Yin_C_G1028_v1.md#support), meaning monic minimizers at strict decreases of the least positive total logarithmic measure through degree \(d\), with \(\mu\to0\).
The [reciprocity theorem of Smy71, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies there to algebraic units different from one once \(\exp(\mu)\) is below the real root greater than one of \(X^3-X-1\).
We retain the [qualification on the constant case in the proof, pp. 169–175](../audits/literature/Smy71/Yin_U001.md#smy71-u001).
Take a power of two \(n\) and put
\[
 \begin{gathered}
 \frac{\log(3d)}{\sqrt\mu}\le n\le\frac{2\log(3d)}{\sqrt\mu},
 \qquad q=nd,\qquad M=q^4,\qquad b=\lceil10q\log(2M)\rceil,\\
 k\in\{2dbM,2dbM+1\},\qquad h=k-g,\qquad
 N=nk,\qquad m=nh=N-ng,\qquad p_c=X^{-g}P,\\
 \theta=X\,d/dX,\qquad S_j=nN^{7/2-j}\quad(j=1,2).
 \end{gathered}                                                        \tag{1}
\]
In particular \(q^6\le N\le q^7\) and \(m=N-q/2\) by the displayed choices for large \(d\).

Suppose \(A\in\mathbb Z[X]\) is monic, squarefree and reciprocal of degree \(2N\) with \(A(0)=1\), \(A\equiv X^N\bmod P^n\) and \(n\mid\theta A\) coefficientwise.
Set
\[
 Z=\frac{X^{-m}A}{P^n},\qquad G_j=\frac{\theta^j Z}{nZ},\qquad
 F_1=P\frac{\theta A}{n}-(hP+\theta P)A .
\]
For a number field \(K\) of arbitrary degree take \(B,C\in\mathcal O_K[X,X^{-1}]\), not both zero, and set
\[
 R=BG_2+CG_1,\qquad Y=P^2R .
\]
Throughout require cancellation of the auxiliary poles, meaning \(Y\in K[X,X^{-1}]\).
Then \(Y\) has algebraic integer coefficients.
Retention of all double poles means \(B(\alpha)\ne0\) at every root \(\alpha\) of \(P\), equivalently \(R\) has a double pole at each such root.

Use the uniform average \(\mathbb E_\sigma\) over all complex embeddings of \(K\), including both members of each complex pair.
For \(Y\ne0\) the [joint torus height before common division](Yin_C_G0904_v313.md#places) is
\[
 H=T(Y,P^2)=\mathbb E_\sigma\int\log\max(|Y^\sigma|,|P|^2)\,d\nu
             =2\mu+\mathbb E_\sigma I(R^\sigma).
\]
The finite contribution vanishes by integrality and monicity of \(P\).
For Euclidean coefficient norms write
\[
 \mathcal L_\sigma=
 \left(\frac{\|B^\sigma\|_2^2}{S_2^2}
       +\frac{\|C^\sigma\|_2^2}{S_1^2}\right)^{1/2},
 \qquad
 \log\mathcal L=\mathbb E_\sigma\log\mathcal L_\sigma .
\]
For integer pairs \(\mathcal L\) is just the displayed Euclidean expression.
A common monomial shift of \(B,C\) shifts \(Y\) by the same monomial and preserves these costs and the orders at the roots of \(P\).

**A square modulo a prime.**
Use \(k=2dbM\), a prime \(N^{12}<p<2N^{12}\) and bars for reduction modulo \(p\).
Assume
\[
 \bar A=W^2,\qquad W\in\mathbb F_p[X]\ \text{monic reciprocal and squarefree},
 \qquad \deg W=N,\quad W(0)=1,\quad W\equiv X^{N/2}\pmod{\bar P^n}.
\]
This includes every such choice in [C1029 v5](Yin_C_G1029_v5.md#assembly), which adopts [the parameters and equations of v1](Yin_C_G1029_v1.md#statement) with the [corrected local calculation](Yin_C_G1029_v5.md#calculation).
For ordinary polynomials \(B,C\) with degrees at most \(N\),
\[
                   \boxed{Y\ne0,\qquad H\ge\log h.}                    \tag{2}
\]
This bound holds without a norm constraint and without requiring retention of the double poles.

For an integer \(0\le t\le N\), suppose \(B,C\) are ordinary polynomials of degrees at most \(N+t\) with \(B\ne0\).
Put \(J=C+\theta B\) and let \(e\) be the maximum degree of the relatively prime numerator and denominator of \(J/B\) over \(K\), with \(e=0\) for a constant.
For \(e>0\),
\[
 \boxed{\quad (e-t)_+\log p
     \le e\,\mathbb E_\sigma\log(\|B^\sigma\|_2\|J^\sigma\|_2).\quad}     \tag{3}
\]
In particular \(\mathcal L\le L_0\) for a fixed \(L_0>0\) implies
\[
                   e\le(36/23+o(1))t.                                \tag{4}
\]
The error tends to zero as \(d\to\infty\), uniformly in \(t,W,A,K\) for fixed \(L_0\).

For integer pairs retaining all double poles there is a further restriction when \(\deg B=N+t\), \(B(0)\ne0\) and \(\bar B\ne0\).
Take the monic gcd \(D_B=\gcd(B,J)\) over \(\mathbb Q\).
Then
\[
 \boxed{\quad
 U_R=P^4(C\theta R-R\theta C+nR^2)\in\mathbb Z[X]\setminus\{0\},
 \qquad \deg\gcd(D_B,U_R)\ge N-e .\quad}                                \tag{5}
\]
For integer pairs on the actual rounded lifts of v5, a fixed norm bound \(\mathcal L\le L_0\) and retention imply these extra hypotheses for large \(d\) when the least exponent in the combined support is zero and the largest is \(N+t\).

**Coefficients of unrestricted degree.**
Return to the general hypotheses of (1) on the parameters and \(A\).
For two cancelling pairs for the same \(A\), indicated by subscripts \(1,2\), we have
\[
 B_1C_2-B_2C_1\ne0
 \quad\Longrightarrow\quad
 \mathrm m(A)\le\log(2S_1S_2\mathcal L_1\mathcal L_2),                 \tag{6}
\]
where \(\mathcal L_i\) here denotes the geometric mean for pair \(i\).
The pairs may be over different number fields.
If \(\mathrm m(A)>\log(2S_1S_2L_0^2)\) with \(L_0\ge1\), every cancelling pair of cost \(\mathcal L\le L_0\) has \(B\ne0\), and all such pairs have the same quotient \(C/B\), satisfying
\[
                         (C/B)(1/X)=-(C/B)(X).                        \tag{7}
\]
The strict inequality holds eventually for the actual rounded constructions of v5 and v3 and for the modification below at each fixed \(L_0\).

Suppose now that \(R\) retains all double poles.
For \(Q\in\mathbb Z[X,X^{-1}]\) with \(P\nmid Q\) and \(n\mid\theta Q\) coefficientwise, put
\[
 M_Q=\max_{j=1,2} S_j\left|QG_j-\frac{\theta^jQ}{n}\right|.
\]
Then
\[
 \boxed{\quad
             \log\mathcal L\ge -2\mu-\log2-\int\log M_Q\,d\nu .
       \quad}                                                        \tag{8}
\]

**The two rounded constructions and a change of the central coefficient.**
Require \(n<2\log(3d)/\sqrt\mu\) in (1) and choose \(k\) so that \(h\) is odd, as in [C1029 v3](Yin_C_G1029_v3.md#statement).
For the actual first and second constructions there, with the constant parameter in \([N^{1000},N^{1000}+10N]\), (8) gives respectively
\[
        \boxed{\mathcal L\gg N^{1991/2},\qquad
               \mathcal L\gg N^{1951/2}.}                            \tag{9}
\]
The first has primitive squarefree \(F_1\).
The second has the prescribed cube divisor of \(F_1\) in v3 (3).

Write \(T_i=X^i+X^{-i}\) for \(i>0\), put \(l=n\lfloor h/2\rfloor\), \(a_0=N^{10}\), and take
\[
 s\in\{\lceil N^{7/2}\rceil,\lceil N^{7/2}\rceil+1\},
 \qquad Q_s=s+T_l,\qquad t_s=a_0s+\Delta,\qquad 0\le\Delta\le10N .
\]
In the first construction add \(a_0T_l\) to the rounded Laurent polynomial before the two adjustments of v3 and use the integer \(t_s\) in place of its constant parameter.
The same adjustments and the same integer \(\Delta\) work for both values of \(s\).
Each resulting \(A\) satisfies the congruences, positivity and integral expansion conclusions of v3 (1), with \(A\) squarefree and \(F_1\) primitive and squarefree.
Let \(E\) be the union of the arcs of angular radius \(2\pi/M\) about the directions of the roots of \(P\).
For both choices,
\[
 \begin{aligned}
 \mathrm m(A)-n\mu&=\log(2na_0s)+o(1),&
 I(A^{1/n}/P)&=\frac{\mathrm m(A)-n\mu}{n}\asymp\frac{\log q}{n},\\
 I(S_jG_j)&=O(d\log q/M)\quad(j=1,2),&
 c_*&\le M_1\le1\quad\text{off }E ,
 \end{aligned}                                                       \tag{10}
\]
where \(c_*>0\) is absolute, \(M_1\) denotes \(M_Q\) for \(Q=1\) and the integral involving the radical uses only its modulus.
For at least one choice \(P\nmid Q_s\).
For every such choice, any cancelling pair retaining all double poles satisfies
\[
                           \boxed{\mathcal L\gg N^{11/2}.}            \tag{11}
\]
All implied constants are absolute except for the indicated dependence on fixed norm bounds.

<a id="poles"></a>
## The cancellation equation and the two ends

In [C1029 v2, (8)](Yin_C_G1029_v2.md#recursion) take \(m_0=m=nh\).
Here \(A\) is coprime to \(P\) since \(A\equiv X^N\bmod P\) and \(P(0)=1\).
Thus
\[
 F_2=P\theta F_1-\big(mP+(n+1)\theta P\big)F_1,\qquad
                   AY=BF_2+CPF_1 .
\]
Both \(F_i\) are integral by \(n\mid\theta A\).
As \(A\) is monic, division after a monomial shift gives \(Y\in\mathcal O_K[X,X^{-1}]\) whenever \(Y\) is Laurent.
At a root \(\alpha\) of \(P\) we have
\[
 F_1(\alpha)=-\theta P(\alpha)A(\alpha),\qquad
 Y(\alpha)=(n+1)(\theta P(\alpha))^2 B(\alpha).
\]
Since \(\alpha\ne0\) and the root is simple, this proves the criterion for the double pole of \(R\).
It uses no bound for the regular term of \(G_1\) there.

At a root \(\beta\) of \(A\), the function \(Z\) has a simple zero.
The only possible extra pole of \(R\) there is simple, and it disappears precisely when \(B\theta^2 Z+C\theta Z\) vanishes there.
Differentiating \(Z=X^{-m}P^{-n}A\), dropping the terms containing \(A\) at \(\beta\) and clearing \(P\) gives the [cancellation equation retained by v5](Yin_C_G1029_v1.md#poles)
\[
 A\mid B\big(P\theta^2 A-2(mP+n\theta P)\theta A\big)+CP\theta A .       \tag{12}
\]
This test at all the roots suffices since \(A\) is squarefree.
For ordinary \(B,C\) the quotient in (12) belongs to \(\mathcal O_K[X]\) by monic division.

For an ordinary pair of degree at most \(L\) in each entry, write \(B_i,C_i\) for the coefficients of \(X^i\), allowing zeros.
At zero and infinity \(Z\) has poles of order \(m\), since \(2N-m-nd=m\).
The respective limits of \(G_1\) are \(-h,h\), and those of \(G_2\) are both \(mh\).
It follows that \(Y\) is an ordinary polynomial of degree at most \(L+2d\) if nonzero, and
\[
             Y_0=h(mB_0-C_0),\qquad
             Y_{L+2d}=h(mB_L+C_L).                                   \tag{13}
\]
If one displayed coefficient is nonzero, the root formula bounds \(\mathrm m(Y^\sigma)\) below by the logarithm of its modulus at each embedding.
For the constant coefficient this follows by reversing the polynomial.
The nonzero second factor in (13) has absolute field norm at least one.
Averaging and using \(H\ge\mathbb E_\sigma\mathrm m(Y^\sigma)\) gives \(H\ge\log h\).

<a id="square"></a>
## Every squarefree choice at the first degree

We give the reduction in [v1 (14) as adopted in v5](Yin_C_G1029_v1.md#degree) also over \(\mathcal O_K/p\mathcal O_K\) for use in (3).
The polynomials \(\bar P\) and \(\theta W\) are units modulo \(W\) over \(\mathbb F_p\).
For \(\bar P\) this follows from \(W\equiv X^{N/2}\bmod\bar P^n\) and \(\bar P(0)=1\).
For \(\theta W\) it follows from squarefreeness and \(W(0)=1\).
The inverse identities remain valid after extension to the quotient ring, even if it has nilpotents.

Reduce (12) with \(\bar A=W^2\).
The identities \(\theta(W^2)=2W\theta W\) and \(\theta^2(W^2)=2(\theta W)^2+2W\theta^2W\) give \(2\bar P\bar B(\theta W)^2=0\bmod W\).
Hence \(\bar B=Wu\).
After substitution and division by \(W\) the remaining condition is \(2\bar P\theta W(u\theta W+\bar C)=0\bmod W\).
Division and cancellation by the monic \(W\) are valid over the quotient ring.
We obtain
\[
               \bar B=Wu,\qquad \bar C=-u\theta W+Wv,\qquad
               \bar J=W(v+\theta u).                                \tag{14}
\]
For \(L=N+t\) the degrees of \(u,v\) are at most \(t\), since \(\deg W=N\), \(W\) is monic and \(\deg\theta W\le N\).

At \(L=N\), consider the homogeneous linear system for the coefficients of \(B,C\) consisting of the remainder equations in (12) and both vanishing conditions in (13) after division by \(h\).
It has an integer matrix because \(A\) is monic.
Over \(\mathbb F_p\), (14) gives constants \(u,v\) and the two conditions become
\[
                    v=mu,\qquad v-Nu=-mu.
\]
We have \(0<2m-N=N-nd<p\), whence \(u=v=0\).
The system has full column rank modulo \(p\), so a full column minor is a nonzero integer.
It has full column rank over every number field.
Consequently a nonzero cancelling pair at this degree has a nonzero coefficient in (13).
This proves (2) over varying rings of integers without making any assumption on the reduction of the given pair.
The [degree calculation adopted in v5](Yin_C_G1029_v1.md#degree) also gives an integer pair retaining the double poles at this degree and excludes nonzero pairs below it.

<a id="minors"></a>
## The reduced degree of the quotient of two rows

Let \(e>0\) as in (3) and take coefficient columns of the polynomials
\[
                X^i B,\quad X^i J\qquad(0\le i<e)
\]
through degree \(N+t+e-1\).
These \(2e\) columns are independent over \(K\).
In fact, write \(J/B=U/V\) in relatively prime terms.
A dependence \(fB+gJ=0\) with both multiplier degrees below \(e\) implies \(fV+gU=0\).
Then \(U\mid f\) and \(V\mid g\), and one of \(U,V\) has degree \(e\), forcing both multipliers to vanish.

Take a nonzero square minor \(\Delta_0\) of size \(2e\).
By (14) the reduced columns are combinations of the \(t+e\) columns of \(X^iW\) for \(0\le i<t+e\), restricted to the same rows.
Lift these generators and the coefficients of the combinations to \(\mathcal O_K\).
Each original column equals its lifted combination plus \(p\) times an integral column.
In expanding the determinant, every term using more than \(t+e\) lifted combinations vanishes by linear dependence over \(K\).
Thus
\[
                         \Delta_0\in p^{(e-t)_+}\mathcal O_K .
\]
In particular its absolute field norm is at least \(p^{(e-t)_+[K:\mathbb Q]}\).
This argument keeps the full rational prime even at ramified places.

At each embedding, subtract from each column its orthogonal projection onto the span of the preceding columns.
These subtractions preserve the determinant and decrease or preserve each column length.
The absolute determinant of the orthogonal columns is the product of their lengths, by taking the determinant of their Gram matrix.
This is the elementary orthogonalization used in [C904 v284, (4)](Yin_C_G0904_v284.md#rows), with the successive spans as in [Axl24, fourth edition, 6.32, p. 201](../audits/literature/Axl24/readme.md#schur).
The original lengths after row restriction are at most \(\|B^\sigma\|_2,\|J^\sigma\|_2\), respectively.
Taking the product over embeddings gives (3).

Since \(N+t\le2N\) and \(NS_2=S_1\), we have
\[
 \|J^\sigma\|_2\le\|C^\sigma\|_2+2N\|B^\sigma\|_2\le3S_1\mathcal L_\sigma .
\]
The mean on the right of (3) is at most \(\log(3n^2N^4 L_0^2)\) when \(\mathcal L\le L_0\).
Now \(n\le q\le N^{1/6}\), so for \(e>t\)
\[
             12(e-t)\log N\le e\big((13/3)\log N+O_{L_0}(1)\big).
\]
Rearrangement gives (4), which also holds for \(e\le t\).
In particular \(t=0\) forces \(e=0\) under this norm bound for large \(N\).

<a id="common"></a>
## A forced common divisor in the differentiated equation

For (5) let \(D_0=\gcd(D_B,A)\) be monic.
Since \(J/B\) has reduced denominator \(B/D_B\) up to a scalar and \(\deg J\le\deg B=N+t\), we have \(\deg D_B=N+t-e\).
At a zero of \(D_0\), (12) and \(P\theta A\ne0\) force \(C=0\).
Then \(J=0\) gives \(\theta B=0\) there.
These zeros are nonzero and simple in \(D_0\), so \(D_0^2\mid B\).
The monic rational divisor \(D_0\) of the monic integer polynomial \(A\) is integral.
Indeed, writing both monic rational factors as primitive integer polynomials divided by their positive leading coefficients, their numerator product is primitive by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
Hence the product of the two leading coefficients is one.
Monic division now gives \(D_0^2\mid B\) over the integers.
Modulo \(p\) this yields \(\bar D_0^2\mid Wu\) with \(u\ne0\).
For each factor of multiplicity \(a\ge1\) in \(\bar D_0\), its multiplicity in \(u\) is at least \(2a-1\ge a\) since \(W\) is squarefree.
Thus \(\deg D_0\le\deg u\le t\).

Differentiate \(B\theta^2Z+C\theta Z=nRZ\) once, multiply by \(C\) and use the original equation to replace \(C\theta Z\).
The coefficient of \(\theta^2 Z\) in the differentiated equation is \(J\).
After substitution we get
\[
 n(C\theta R-R\theta C+nR^2)Z
 =CB\theta^3 Z+\big(CJ-B(\theta C-nR)\big)\theta^2 Z .                \tag{15}
\]
At every zero of \(D_B\), the functions \(R,Z\) and their derivatives are regular, since \(B(0)\ne0\) and \(B\) avoids the roots of \(P\).
The right side vanishes to at least the multiplicity in \(D_B\).
On the left the order of \(Z\) there equals the multiplicity in \(A\).
Also
\[
 U_R=C(P^2\theta Y-2PY\theta P)-P^2Y\theta C+nY^2
\]
is integral and takes the nonzero value \(nY(\alpha)^2\) at each root \(\alpha\) of \(P\).
Consequently \(D_B/D_0\mid U_R\), which proves (5) with multiplicities.

For the actual [rounded lifts and estimates of v5](Yin_C_G1029_v5.md#assembly), the integer norm bound gives \(H=O_{L_0}(1)\) by [v1 (3), (6)](Yin_C_G1029_v1.md#estimates) for \(Y\ne0\).
Both expressions in (13) must then vanish for large \(d\), since \(h\to\infty\).
At each occupied end the corresponding coefficient of \(B\) must be nonzero.
Finally \(\|B\|_2\le L_0 nN^{3/2}<p\) for large \(d\), giving \(\bar B\ne0\).
In particular for \(t=o(N)\) the degree of the common divisor in (5) is at least \(N-o(N)\) by (4).

<a id="direction"></a>
## Comparing two pairs for the same auxiliary polynomial

In this comparison the subscripts on \(B_i,C_i\) label the pairs in (6).
Work over a common number field containing the coefficients of both pairs.
Extending the field preserves the averages since the embeddings of each original field occur with equal multiplicity, as in [C904 v313](Yin_C_G0904_v313.md#places).
At every zero of \(A\) the coefficient of \(C\) in (12) is nonzero.
Thus the two rows \((B_i,C_i)\) there have determinant zero.
By squarefreeness, \(A\mid D_*=B_1C_2-B_2C_1\) over the field, and monic division after a shift gives an integral Laurent quotient.
If \(D_*\ne0\), the mean measure of that quotient is nonnegative by the absolute norm of its nonzero leading coefficient and the root formula.
It follows that
\[
 \mathrm m(A)\le\mathbb E_\sigma\mathrm m(D_*^\sigma).
\]

We use \(\int |F|^2\,d\nu=\|F\|_2^2\) for Laurent polynomials by integrating each monomial on the full circle in the [convention of Sha23, top of p. 97](../audits/literature/Sha23/readme.md#fourier-scope).
At each embedding the integral of the modulus of a product is at most the product of the two Euclidean coefficient norms.
For two nonzero factors, divide their moduli by their respective norms and bound the product of the normalized moduli by the mean of their squares.
Hence \(\int|D_*^\sigma|\,d\nu\le2S_1S_2\mathcal L_{1,\sigma}\mathcal L_{2,\sigma}\).
For a nonnegative integrable function of positive mean the mean logarithm is at most the logarithm of the mean by the tangent line inequality.
Apply this to \(|D_*^\sigma|\) and average to obtain (6).

If \(B=0\), then \(A\mid C\) by (12), so the same reasoning yields \(\mathrm m(A)\le\log(S_1\mathcal L)\).
This contradicts the strict inequality before (7) when \(\mathcal L\le L_0\).
Thus the vanishing of every two-row determinant under that inequality gives a common ratio.
Since \(Z(1/X)=Z(X)\), inversion fixes \(G_2\) and negates \(G_1\).
The pair \((B(1/X),-C(1/X))\) therefore gives \(R(1/X)\) and also cancels the auxiliary poles, using \(P(1/X)^2=X^{-2d}P(X)^2\).
It has the same norms, proving (7).

For the rounded construction of v5, the [mass calculation retained from v1](Yin_C_G1029_v1.md#circle) gives
\[
 \mathrm m(A)-\log(S_1S_2)=n\mu+\log(2p/n)+O(1)\longrightarrow+\infty .
\]
This particular use of (6) requires the mass bound for the lift.
The congruence with \(W^2\) alone suffices for the reduction (14).

<a id="comparison"></a>
## Comparing with an integral Laurent polynomial

Form the rational function and its numerator
\[
 R_Q=QR-\frac{B\theta^2Q+C\theta Q}{n},\qquad
 Y_Q=P^2R_Q=QY-P^2\frac{B\theta^2Q+C\theta Q}{n}.
\]
Since \(n\mid\theta Q\), also \(n\mid\theta^2Q\), so \(Y_Q\) is integral Laurent.
Irreducibility of \(P\) and \(P\nmid Q\) give \(Q(\alpha)\ne0\) at every root of \(P\).
The second term of \(R_Q\) is regular there.
Thus \(R_Q\) retains all the double poles, and \(Y_Q(\alpha)=Q(\alpha)Y(\alpha)\ne0\).
In particular \(Y_Q\) is nonzero.
The root formula and the absolute norm of its leading coefficient give
\[
             0\le\mathbb E_\sigma\mathrm m(Y_Q^\sigma)
                   =2\mu+\mathbb E_\sigma\int\log|R_Q^\sigma|\,d\nu .
\]
At each embedding put \(V_\sigma=(|B^\sigma|^2/S_2^2+|C^\sigma|^2/S_1^2)^{1/2}\).
Pointwise \(|R_Q^\sigma|\le 2M_Q V_\sigma\).
At least one rational function defining \(M_Q\) is nonzero since \(R_Q\ne0\).
The logarithm of \(M_Q\) is integrable since it is bounded below by the logarithm of one such nonzero scaled modulus and above by the sum of the two positive logarithms.
The same integrability holds for \(V_\sigma\) by comparison with the nonzero entries.
Using the full-circle identity above gives
\[
             \int\log V_\sigma\,d\nu
                 \le\tfrac12\log\int V_\sigma^2\,d\nu
                 =\log\mathcal L_\sigma .
\]
This proves (8).

For comparison the positive logarithm alone gives, at each embedding,
\[
 I(R^\sigma)\le \log2+I(S_1G_1)+I(S_2G_2)
                      +\tfrac12\log(1+\mathcal L_\sigma^2).            \tag{16}
\]
Indeed use \(Q=1\) in the pointwise estimate and bound \(\log^+ V_\sigma\) by \(\tfrac12\log(1+V_\sigma^2)\).
A uniform bound on the two derivative integrals and on every \(\mathcal L_\sigma\) suffices for bounded \(H\).
The lower bound (8) uses the full signed integral of the logarithm of \(M_Q\).

<a id="arcs"></a>
## Uniform control on the exceptional arcs

Use the parameters of v3 and let \(\delta=\nu(E)\le2d/M\).
The estimates here also apply to the modified \(A\) below.
In [v3 (14)–(15)](Yin_C_G1029_v3.md#arcs) the distance estimates use only the root counts and nonzero constant terms.
With \(s_0=2N+d\) and \(\rho(X)=\min(1,\min_{(AP)(z)=0}|X-z|)\), they give
\[
 \int_E\log^+\frac1{|P|}\,d\nu\le d\delta(1+\log(1/\delta)),\qquad
 \int_E\log(1/\rho)\,d\nu\le\delta(1+\log(s_0/\delta)).
\]
Indeed the integral of \(\log^+(\epsilon/|X-z|)\) over the circle is at most \(\epsilon\) for \(z\ne0\), \(0<\epsilon\le1\), by the angular estimate there.
For the first inequality apply it at \(\epsilon=\delta\) to each root of \(P\).
For the second use \(\epsilon=\delta/s_0\) and bound the maximum of the positive logarithms by their sum.

Write \(\Lambda=\theta Z/Z\).
Off the finite root set the formula
\[
 \Lambda=-m+\sum_{A(z)=0}\frac{X}{X-z}
                  -n\sum_{P(z)=0}\frac{X}{X-z}
\]
gives \(|\Lambda|\le4N/\rho\) and \(|\theta\Lambda|\le6N/\rho^2\) on the circle.
In fact \(2N+nd\le3N\) and \(|z|\le1+|X-z|\) there.
Since \(\theta^2 Z/Z=\Lambda^2+\theta\Lambda\), this gives
\[
                S_j|G_j|\le22N^{7/2}\rho^{-j}\qquad(j=1,2).
\]
For \(Q=1\) or either \(Q_s\), its modulus and those of \(\theta Q,\theta^2Q\) are bounded by an absolute power of \(N\) on the circle.
Thus
\[
 \int_E\log^+ M_Q\,d\nu+
 \sum_{j=1}^2\int_E\log^+(S_j|G_j|)\,d\nu
            \ll\delta(1+\log N+\log(1/\delta))\ll d\log q/M .          \tag{17}
\]
The last estimate follows from \(\delta\le2d/M\), monotonicity of \(x(1+\log(1/x))\) for \(0<x\le1\), and (1).
In particular \(\delta\log N=o(1)\).
For the choices of \(Q\) in (17), a bound \(M_Q\ll N^{-\lambda}\) off \(E\) with fixed \(\lambda>0\) gives \(\int\log M_Q\,d\nu\le-\lambda\log N+O_\lambda(1)\) whenever \(M_Q\) is not identically zero.
Consequently (8) gives \(\mathcal L\gg_\lambda N^\lambda\) when \(P\nmid Q\) and \(n\mid\theta Q\).

<a id="lifts"></a>
## The two fixed constructions with a large constant term

We specify the choices used from [v3 (5)–(9)](Yin_C_G1029_v3.md#lift).
For a Laurent polynomial write \(\ell\) for its absolute coefficient sum and call the largest absolute exponent its radius.
Use \(u=0,D=1,f=0\) for the first choice.
For the second use the [monic multiple \(F\) of \(P\) in v3](Yin_C_G1029_v3.md#factor) of degree \(d^5+1\), with \(F(0)=1\) and \(\ell(F)\le d^{14}\), and put
\[
       u=F(X)F(1/X)(d+2+X+X^{-1}),\qquad D=1+u,\qquad f=d^5+2 .
\]
Thus \(f\) is the radius of \(D\) in either case.
Let \(\Phi(y)=\sum_{i=0}^n(-1)^i\binom{i+3}{3}y^i\), and let \(U\) be the [real symmetric Laurent polynomial of v3](Yin_C_G1029_v3.md#lift) formed from all root directions with the present \(M,b,n\).
The inputs used here are \(0\le U\le1\) on the circle, radius less than \(N/2\), and \(U\equiv1\bmod p_c^n\) over the reals.
With \(T_i=X^i+X^{-i}\) write
\[
 \begin{aligned}
 L_c&=p_c+D^4\big((1-p_c)\Phi(u)+p_c^n T_{k-4f-ng}\big),& L&=X^k L_c,\\
 A_{0,c}&=p_c^n(1+D^4T_{m-4f})+D^4\Phi(u)U,&
 J_0&=\frac{A_{0,c}-L_c^n}{2n p_c^nD^4}.
 \end{aligned}
\]
By the interpolation in v3, \(J_0\) has radius at most \(m-4f-1\).
Round to nearest integers in symmetric pairs, with one rounding at zero.
Denote the result after the allowed adjustments by \(J_*\), separate from \(J=C+\theta B\).
For \(D=1\) the [two adjustments of v3](Yin_C_G1029_v3.md#simple) add \(cT_{m-1}+aT_1\) with integers \(0\le c<h,\ 0\le a\le10N+10\).
For nonconstant \(D\) use the rounded polynomial unchanged.
With \(t_0\) the [common integer in v3](Yin_C_G1029_v3.md#constant) in \([N^{1000},N^{1000}+10N]\), the two polynomials and the resulting functions are
\[
 \begin{aligned}
 A&=L^n+2nP^n X^m(D^4J_*+t_0),\\
 Z&=1+2nt_0+W_0+V,\qquad
 W_0=D^4\big(T_{m-4f}+2n(J_*-J_0)\big),\qquad
 V=D^4\Phi(u)U p_c^{-n}.
 \end{aligned}                                                       \tag{18}
\]
These are the first and second pairs of v3 with the stated squarefreeness of \(A\) and the [respective conclusions on \(F_1\)](Yin_C_G1029_v3.md#statement).
In particular (18) fixes the size of the constant used in (9).

Keep the linear bound from the actual adjustments in [v3 (12)](Yin_C_G1029_v3.md#bounds),
\[
 \ell(J_*-J_0)\le(2N+1)/2+2h+2(10N+10)\ll N .
\]
Writing \(w=\ell(D^4)\), we have \(w=1\) in the first case and \(w\le q^{120}\le N^{20}\) in the second by [v3 (5)](Yin_C_G1029_v3.md#factor).
The radius of \(W_0\) is at most \(m\), so
\[
 \ell(W_0)\ll wnN,\qquad |\theta^jW_0|\ll wnN^{j+1}\quad(0\le j\le2)
\]
on the circle.
By [v3 (12)–(13)](Yin_C_G1029_v3.md#bounds), \(V\ge0\) there wherever finite and \(|\theta^jV|\le1\) off \(E\) for \(0\le j\le2\).
Thus \(Z\ge nt_0\) wherever finite on the circle, and \(\mathrm m(A)\ge n\mu+\log(nt_0)\) by integration.
This proves the strict inequality before (7) in both cases since \(S_1S_2=n^2N^4\).

For \(j=1,2\), the constant in (18) disappears on differentiation, and off \(E\)
\[
 S_j|G_j|
   =N^{7/2-j}\frac{|\theta^jZ|}{|Z|}
   \ll \frac{wN^{9/2}}{t_0}.
\]
Take \(Q=1\) in (8) and (17).
The respective exponents are \(1000-9/2=1991/2\) and \(1000-20-9/2=1951/2\).
This gives (9) independently of both coefficient degrees.

<a id="choices"></a>
## Preserving both integral expansions and the prescribed orbit

For the modification take \(D=1\) in (18), so \(L_c=1+p_c^n T_{k-ng}\).
Write \(J_{\rm r}\) for the initial rounding of \(J_0\) and put
\[
  J_*=J_{\rm r}+a_0T_l+cT_{m-1}+aT_1,\qquad
  A=L^n+2nP^n T,\qquad T=X^m(J_*+t_s).
\]
Since \(h\) is odd,
\[
                 2l=m-n=N-ng-n,\qquad l/N\longrightarrow1/2 .
\]
In particular \(1<l<m-1\) for large \(d\).
The support of \(T\) stays in \([1,2m-1]\) and its coefficients are symmetric about \(m\).
The polynomial \(L\) is monic reciprocal of degree \(2k\) with \(L(0)=1\) and \(L\equiv X^k\bmod P^n\) by the first construction of v3.
Since \(2m+nd=2N\), the added term in \(A\) is symmetric about \(N\) and avoids the two endpoints.
Thus \(A\) is monic reciprocal of degree \(2N\), \(A(0)=1\), and
\[
 A\equiv L^n\bmod 2nP^n,\qquad A\equiv X^N\bmod P^n,\qquad
 \theta A/n=L^{n-1}\theta L+2\theta(P^nT)\in\mathbb Z[X].
\]

The [integral expansion argument in v3 (10)](Yin_C_G1029_v3.md#branches) applies with this \(T\).
In detail the power series \(f_0(Y)=(1+2nY)^{1/n}\) with constant term one is integral by the [dyadic root test, C858 v4 (1)](Yin_C_G0858_v4.md#root-test), using the witness one modulo \(2n\).
One can check these coefficients directly.
At two the valuation of \((2n)^i\binom{1/n}{i}\) is \(i-\operatorname{ord}_2(i!)\ge1\) for \(i\ge1\), since all \(1-jn\) are odd and the sum of \(\lfloor i/2^j\rfloor\) for \(j\ge1\) is less than \(i\).
At odd primes coefficient recursion divides only by the unit \(n\).
Now \(L f_0(P^nT/L^n)\) has \(n\)-th power \(A\).
The argument of \(f_0\) vanishes at zero and infinity because \(T(0)=0\) and \(\deg(P^nT)<2N\).
This gives expansions in \(1+X\mathbb Z[[X]]\) and in \(X^{2k}(1+X^{-1}\mathbb Z[[X^{-1}]])\).
In the completion \(\varprojlim_i\mathbb Z[X]/(P^i)\), \(X\) is invertible by \(P(0)=1\) and \(L\) is a unit by its congruence with \(X^k\).
The same series therefore gives a root congruent to \(X^k\bmod P^n\).

We verify that the selections of \(c,a,\Delta\) can be shared.
The coefficient of \(X\) in \(A\) is unaffected by \(a_0T_l,aT_1,t_s\) since all their contributions start above degree one.
With \(A_1=[X]A,\ P_1=[X]P\), adding \(cT_{m-1}\) changes \(A_1/n\) by \(2c\).
Since \(h\) is odd, choose \(0\le c<h\) so that
\[
               [X]F_1=A_1/n-P_1-h(A_1+P_1)\equiv1\bmod h .
\]
Together with \(F_1(0)=-h\) this gives primitivity.

By the identity \(F_1=X^m P^{n+1}\theta Z/n\) the choice of \(t_s\) has no effect on \(F_1\).
Inversion negates \(\theta Z\), so \(F_1(\pm1)=0\) since \(P(\pm1)\ne0\).
Adding \(aT_1\) gives
\[
 F_1=(X^2-1)(R_0+aQ_0),\qquad
 R_0=F_1|_{a=0}/(X^2-1),\qquad Q_0=2X^{m-1}P^{n+1}.
\]
Here \(R_0,Q_0\) are coprime by the constant term and \(F_1(\alpha)=-\theta P(\alpha)\alpha^N\ne0\) for \(P(\alpha)=0\).
The leading coefficient of \(F_1\) in degree \(2N+d\) is \(2k-h-d=h\), so \(\deg R_0=2N+d-2\) and \(\deg R_0-\deg Q_0=m-1>0\).

For coprime polynomials \(U_0,V_0\) with \(\deg U_0>\deg V_0\), \(V_0\ne0\), a multiple root of \(U_0+xV_0\) determines \(x=-U_0/V_0\) there and is a root of \(U_0'V_0-U_0V_0'\).
The latter polynomial is nonzero by the degree difference and has degree less than \(2\deg U_0\).
For \(R_0,Q_0\) exclude also the two possible parameters for roots at \(1,-1\), since \(Q_0(\pm1)\ne0\).
Fewer than \(2(2N+d-2)+2<10N+10\) values are excluded, so one integer \(0\le a\le10N+10\) gives squarefree \(F_1\) for both choices of \(s\).

For each \(s\), the parameter \(t_s\) lies in its own interval \([a_0s,a_0s+10N]\).
In \(A\) the coefficient of \(\Delta\) is \(2nX^mP^n\) of degree \(m+nd<2N\).
At \(\Delta=0\) the polynomial has constant term one and takes value \(\alpha^N\) at every root of \(P\), giving coprimality with that coefficient.
The multiple root count therefore excludes fewer than \(4N\) values of \(\Delta\) for each \(s\).
Their union excludes fewer than \(8N\), leaving a common integer \(0\le\Delta\le10N\).
This ensures squarefreeness of both auxiliary polynomials.
The two \(Q_s\)'s differ by one, so at least one avoids \(P\).
Also \(n\mid\theta Q_s\) since \(n\mid l\).

<a id="scale"></a>
## Size of the two derivatives after changing the constant

For either \(s\) write
\[
 \begin{aligned}
 Z&=2na_0 Q_s+E_0,\\
 E_0&=1+2n\Delta+T_m+
       2n\big(J_{\rm r}-J_0+cT_{m-1}+aT_1\big)+V,\qquad V=U p_c^{-n}.
 \end{aligned}                                                       \tag{19}
\]
The Laurent part of \(E_0\) has radius at most \(m\) and absolute coefficient sum \(O(nN)\) by the same rounding bound as in (18).
Since \(V\ge0\) on the circle where finite and \(Q_s\ge s-2\) there,
\[
             Z\ge2na_0(s-2)-O(nN)\ge na_0s>1
\]
for large \(d\) wherever \(P\ne0\).
Thus \(X^{-N}A=p_c^n Z>0\) there because \(p_c\) is real and \(n\) is even.
At a circle zero of \(P\), \(X^{-N}A=1\) by the congruence already proved.

Off \(E\), (13) of [v3](Yin_C_G1029_v3.md#bounds) still applies to \(V\) because the kernels and \(P\) have not changed.
Hence
\[
 |\theta^j E_0|\ll nN^{j+1}\quad(0\le j\le2),\qquad
 Z/(2na_0s)=1+O(1/s+N/(a_0s)).
\]
On \(E\) the lower bound above and \(0\le V\le |P|^{-n}\) give
\[
       \left|\log\frac{Z}{2na_0s}\right|\ll 1+n\log^+(1/|P|).
\]
The integral of this upper bound over \(E\) is \(O(\delta+q\delta(1+\log(1/\delta)))=o(1)\) by the arc estimate.
Integration of (19) in logarithms gives the first equality of (10) since \(|A|=|P|^n Z\) almost everywhere.
In particular \(\mathrm m(A)-\log(S_1S_2)\to+\infty\) by \(a_0=N^{10}\), \(s\asymp N^{7/2}\), \(n\le N^{1/6}\) and \(\mu>0\).
As \(Z>1\) almost everywhere, the positive logarithm of \(|A|^{1/n}/|P|\) equals \((\log Z)/n\).
The bounds \(q^6\le N\le q^7\) give the asserted order, and \((\log q)/n\le\sqrt\mu+(\log n)/n\) tends to zero on shrinking records.

For \(j=1,2\), substitute (19) into \(Q_s\theta^j Z-Z\theta^jQ_s\).
The terms containing \(2na_0 Q_s\) cancel, giving
\[
 Q_sG_j-\frac{\theta^jQ_s}{n}
       =\frac{Q_s\theta^j E_0-E_0\theta^jQ_s}{n Z}.
\]
On the complement of \(E\), \(|Q_s|\le s+2\), \(|\theta^jQ_s|\le2l^j\) and \(|Z|\ge na_0s\).
Multiplying by \(S_j\) gives
\[
       M_{Q_s}\ll N^{9/2}/a_0=N^{-11/2},\qquad
       S_jG_j=N^{7/2-j}\frac{\theta^j Q_s}{Q_s}+O(N^{-9}).             \tag{20}
\]
The last error uses \(Q_s\ge s-2\) and \(s\asymp N^{7/2}\).
For \(X=e^{iv}\) the two main terms have moduli
\[
 \frac{2l}{N}\frac{N^{7/2}}{s+2\cos(lv)}|\sin(lv)|,\qquad
 2\left(\frac lN\right)^2\frac{N^{7/2}}{s+2\cos(lv)}|\cos(lv)|.
\]
For either \(s\) the common fraction is \(1+O(N^{-7/2})\) uniformly.
The maximum is bounded below by an absolute positive constant for large \(d\) because \(l/N\to1/2\) and \(\sin^2(lv)+\cos^2(lv)=1\).
For the first upper bound, \(2l/N=1-(ng+n)/N\), so the deficit from one exceeds the errors of orders \(N^{-7/2}\) and \(N^{-9}\) for large \(d\).
The second prefactor \(2(l/N)^2\) is at most \(1/2\).
Consequently both scaled moduli in (20) are at most one off \(E\).
Equation (17) proves the two integral estimates in (10).
For \(P\nmid Q_s\), applying (8) with (17) and the first bound of (20) gives (11).

<a id="limits"></a>
## Consequences for a small height with the prescribed double poles

The height bound (2) applies to every specified squarefree reduction at the first possible degree.
At larger degrees (4) and (5) restrict the same coefficients and leave open the existence of a pair meeting them.
Equation (7) permits a single quotient \(C/B\) even when two distinct quotients would violate (6).
The norm bounds (9) and (11) rule out the proposed uniform coefficient bounds on the indicated lifts.
For the second lift of v3 the [forced divisor](Yin_C_G1029_v3.md#multiple) also gives \(I(R)\ge 2\log d-2\mu\) for integer coefficients and nonzero output.
For the primitive squarefree first numerators the [unrestricted comparison in C1029 v2 (4)–(5)](Yin_C_G1029_v2.md#statement) still applies.

The upper estimate (16) alone gives no lower bound for \(I(R)\) from a large coefficient norm.
If \(R\) retains all the double poles, every \(R^\sigma\) does too since coprimality of \(B\) and \(P\) is preserved under embedding.
All nonzero finite poles of \(R\) are then precisely those roots of \(P\), each of order two, and none is torsion by irreducibility and \(\mu>0\).
Thus [C904 v309 (7)](Yin_C_G0904_v309.md#orders) applies with \(P_2=P\) and \(P_*=P\), giving \(\mu\gg(1+H)^3 e^{-36H}\).
Obtaining an upper bound for \(H\) uniform on shrinking records by a simultaneous choice of \(A,B,C\) remains open.

## Assessment history

### Decision endpoints-minors-and-coefficient-costs

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:26 |
| status | proved |
| reason | I accept the conclusions (2) through (11) at their respective field, degree and construction hypotheses after R3322 and R3325. At degree at most N the square reduction forces a lower bound for the actual output height over any coefficient field. For larger degrees the minor bound and the common divisor test have different hypotheses. In particular the latter uses integer coefficients. The two original lifts and the rescaling give norm restrictions even when the degree is free. The first derivative numerator can be primitive and squarefree throughout the rescaling. These restrictions do not bound the signed output from below for all choices. I retain the corrected pole calculation in v5 and the direct checks of the dyadic extraction used in these constructions in view of the historical digest mismatch in R1497. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1029 v6](#statement) | Height at the first possible endpoint, algebraic minor bounds, common divisors and norm restrictions for differential cancellation, including two central scales. |
| argument | [Integral cancellation](#poles) | Local leading terms and field of definition. |
| argument | [Endpoint](#square) | Height at degree at most N. |
| argument | [Minor bound](#minors) | Restrictions on the reduced ratio. |
| argument | [Common divisor](#common) | Polynomial consequence for integer coefficients. |
| argument | [Two choices](#direction) | Determinant bound and the unique ratio at bounded cost. |
| argument | [Comparison function](#comparison) | Testing a single integral direction against the derivatives. |
| argument | [Arc estimates](#arcs) | Effect of the exceptional sets on logarithmic cost. |
| argument | [Original lifts](#lifts) | Norm lower bounds for the two choices. |
| argument | [Simultaneous choices](#choices) | One adjustment for two central values. |
| argument | [New scale](#scale) | Derivative bounds and the resulting norm obstruction. |
| argument | [Scope](#limits) | Output height and the remaining freedom. |
| dependency | [C1029 v2](Yin_C_G1029_v2.md#statement) | Numerator ideal and unconstrained degree. |
| dependency | [C1029 v5](Yin_C_G1029_v5.md#statement) | Corrected construction. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#statement) | Two prescribed multiplicities. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict records and all powers. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Small reciprocal inputs. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Inspection scope and coefficient convention. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Absolute local weights. |
| dependency | [C1029 v5](Yin_C_G1029_v5.md#assembly) | Retained parts of the construction. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#statement) | Original hypotheses and parameters through the correction in v5. |
| dependency | [C1029 v5](Yin_C_G1029_v5.md#calculation) | Regular local value. |
| dependency | [C1029 v2](Yin_C_G1029_v2.md#recursion) | Integral derivative rows. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#poles) | Pole criterion with v5 replacing the uniform remainder. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#degree) | Degree threshold. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#rows) | Row estimate. |
| dependency | [../audits/literature/Axl24/readme.md](../audits/literature/Axl24/readme.md#schur) | Triangularization. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Polynomial content. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#estimates) | Circle estimates retained by v5. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Fourier scope. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#circle) | Positivity and measure retained by v5. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#arcs) | Kernels and arcs. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#lift) | Integral lift. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#factor) | Choice of the derivative factor. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#simple) | Simplicity conditions. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#constant) | Choice of the constant. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#bounds) | Estimates for the rounded construction. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#branches) | Radical expansions. |
| dependency | [C858 v4](Yin_C_G0858_v4.md#root-test) | Integral dyadic extraction. |
| dependency | [C1029 v3](Yin_C_G1029_v3.md#multiple) | Forced multiplicity. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#orders) | Height lower bound for retained poles. |
| review | [R3322](../audits/reviews/Yin_R_G3322_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3325](../audits/reviews/Yin_R_G3325_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-endpoints-minors-and-coefficient-costs)
