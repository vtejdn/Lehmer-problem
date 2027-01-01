---
author: Yin
---

# The signed cost of a cyclotomic correction for every prime above the degree

<a id="origin"></a>
## Comparing the leading terms at two conjugates

On 1 January 2027 UTC I developed this argument as a research delegate for Sheng Yin in [S94](../strategies/Yin_S_G0094.md#degree) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [degree and prime estimate in C1028 v5](Yin_C_G1028_v5.md#statement) leaves very large primes to consider.
Another delegate proposed eliminating the prime between two conjugates in a minimal relation from the residue identity.
I use the [compressed presentation in C1028 v3](Yin_C_G1028_v3.md#statement) to keep all its exponents in one box.
The first application of an asymmetric height estimate gives many exterior roots at which the leading terms can be separated.
A gap in the offsets from the two leading exponents then makes a second application possible on a quotient at two of these roots.
The coordinating researcher observed that it suffices to exclude fibers containing a tenth of the orbit, which permits a fixed small measure bound without a minimality condition on the polynomial.

<a id="statement"></a>
## The signed integral with unrestricted auxiliary multiplicities

Use natural logarithms and probability arclength \(\nu\) on the unit circle \(\mathbb T\) as in [Den09, arXiv 0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(\log^+t=\log\max(1,t)\) for \(t\ge0\) and \(\log^-t=\log^+(1/t)\) for \(t>0\).
For a nonzero polynomial \(F(X)=c\prod_j(X-z_j)\) and a rational function \(Z\), put
\[
 m(F)=\int_{\mathbb T}\log|F|\,d\nu
   =\log|c|+\sum_j\log^+|z_j|,
 \qquad
 I(Z)=\int_{\mathbb T}\log^+|Z|\,d\nu .
\]
After removing the zeros at the origin, the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Roots count with multiplicity, boundary singularities are logarithmically integrable and Laurent monomial shifts preserve both integrals.
In \(I\) we omit the finitely many poles on the circle and take the modulus after summing all terms.

There are absolute constants \(0<\mu_0\le1\) and \(C_0>0\) with the following property.
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\ge3\), with \(P(0)=1\) and \(0<\mu=m(P)\le\mu_0\).
For a root \(\alpha\) of \(P\) assume
\[
   [\mathbb Q(\alpha^j):\mathbb Q]=d\qquad(j\ge1).
\]
Let \(p>d\) be prime and \(C\) a product of cyclotomic polynomials, allowing either sign, repeated factors and the empty product.
Take any \(E\in\mathbb Z[X^{\pm1}]\) with
\[
   PE\equiv C R\pmod p,\qquad R=dP-XP',
\]
where the congruence is coefficientwise.
Then
\[
 \boxed{\displaystyle
   I\left(\frac{E}{pC}\right)\ge
   \frac18\log\log\log d-C_0 .}  \tag{1}
\]
There is no upper restriction on \(p\), the degrees of the auxiliary factors or the span of \(E\).
In particular (1) holds eventually on every sequence of shrinking monic strict records, uniformly over the indicated corrections.
The proof uses the [asymmetric estimate below](#excess) twice with the same [external verification limits](#sources).

<a id="excess"></a>
## An estimate for complex distances to one

For a number field \(K\) write \(d_K=[K:\mathbb Q]\), \(\delta_K=d_K^{-1}\log|\operatorname{disc}K|\) and \(\mathbb E_K\) for the mean over the \(d_K\) complex embeddings, including both members of each complex pair.
We use the [absolute logarithmic Weil height of Smy08, arXiv math/0701397v2, §§1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and the [place conventions of BGH21, arXiv 2108.09857v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization).
For \(z\in K^\times\) with primitive integer minimal polynomial \(P_z\) of positive leading coefficient,
\[
 h_{\rm abs}(z)=\frac{m(P_z)}{\deg P_z}
   =\frac{1}{d_K}\sum_v [K_v:\mathbb Q_{v_0}]\log^+|z|_v,\qquad
 \rho_K(z)=\frac1{d_K}\sum_{\operatorname{ord}_{\mathfrak p}z\ne0}
   \log N\mathfrak p .
\]
Here \(v_0\) is the place of \(\mathbb Q\) below \(v\), the absolute values extend those on the rationals, and \(\operatorname{ord}_{\mathfrak p}\) is the integer order at a finite prime of absolute norm \(N\mathfrak p\).
The height is independent of the containing field.
The product formula gives \(h_{\rm abs}(1/z)=h_{\rm abs}(z)\), and the local bounds give subadditivity on products and \(h_{\rm abs}(z^j)=|j|h_{\rm abs}(z)\).
In particular
\[
 \mathbb E_K\log^-|\sigma z|\le h_{\rm abs}(z),\qquad
 \rho_K(z)\le 2h_{\rm abs}(z).
\]
The first bound keeps only the infinite places of \(1/z\).
The second counts each nonzero finite order once and is bounded by the finite contributions of \(z\) and \(1/z\) together.

For every \(z\in K\setminus\{0,1\}\) and every integer \(r\ge4\), [Nguyen-Dang, ND26, Hexagon 2612.05226v1, Theorem 2.1, p. 6](../literature/pdf/ND26--hexagon-v1.pdf#page=6) implies
\[
 \mathbb E_K\log^-|1-\sigma z|
 \ll \frac{h_{\rm abs}(z)}r+r^3\rho_K(z)
   +r^{a_*}\big((1+\log d_K)^{a_*}+\delta_K\big),
 \qquad a_*=32^{18}.  \tag{2}
\]
The implied constant is absolute and the exponent comes from [p. 10](../literature/pdf/ND26--hexagon-v1.pdf#page=10).
Indeed, in [ND26 U001, (2.1)](../audits/literature/ND26/Yin_U001.md#nd26-u001) the bounded excess equals
\[
 h_{\rm abs}(z-1)-\frac1{d_K}
   \sum_{\operatorname{ord}_{\mathfrak p}(z-1)>0}\log N\mathfrak p
 =\mathbb E_K\log^-|1-\sigma z|
   +\frac1{d_K}\sum_{\mathfrak p}
   \max(0,\operatorname{ord}_{\mathfrak p}(z-1)-1)\log N\mathfrak p .
\]
This is the height of \(1/(z-1)\) with one step removed at each finite zero of \(z-1\), as in [C901 v624, (7)](Yin_C_G0901_v624.md#excess).

We also use [C944 v5, (5)](Yin_C_G0944_v5.md#discriminants) for \(K'=K(\xi)\), \(b=[K':K]\) and \(\xi\ne0\).
The basis \(1,\xi,\ldots,\xi^{b-1}\) has projective height \((b-1)h_{\rm abs}(\xi)\) by the local maxima, so
\[
   \delta_{K'}\le\delta_K+\log b+2(b-1)h_{\rm abs}(\xi).  \tag{3}
\]
The fractional ideal calculation there permits nonintegral \(\xi\).
Averages over complex embeddings can always be taken in a common finite extension.
For a finite extension \(M/K\), each embedding of \(K\) has \([M:K]\) extensions to \(M\).
Adjoin generators successively and count the distinct roots of each transported minimal polynomial in characteristic zero.
This is the counting argument of [Gent21, arXiv 2111.00499v1, Lemma 7.2, p. 14](../audits/literature/Gent21/Yin_U001.md#normalized-algebraic-square-norm).
We apply (2) in the individual fields specified below, retaining their own \(\rho_K\) and \(\delta_K\).

<a id="scale"></a>
## The size of the prime if the bound fails

Choose \(\mu_0\in(0,1]\) so that every algebraic integer of degree at most ten and total logarithmic measure at most \(\mu_0\) has height zero.
Indeed the coefficient of degree \(b-j\) in a monic polynomial of degree \(b\le10\) and measure \(m\le1\) has modulus at most \(\binom bj e\), by expansion in the roots.
There are only finitely many such integer polynomials.
Take \(\mu_0\) strictly below every positive measure on this finite list.

If no absolute \(C_0\) works, take a sequence of the stated inputs with
\[
 D=\log d,\qquad x=\log p,\qquad I_0=I(E/(pC)),\qquad
   \frac18\log\log D-I_0\longrightarrow+\infty .  \tag{4}
\]
Since \(I_0\ge0\), this forces \(d\to\infty\).
All estimates below apply along that sequence.
Write \(\Omega\) for the roots of \(P\).
They are distinct algebraic units of common height \(h=\mu/d\).
Inversion permutes \(\Omega\), and \(d\) is even since a reciprocal polynomial of odd degree vanishes at \(-1\).
For \(t_\gamma=\log|\gamma|\) we have
\[
 \sum_{t_\gamma>0}t_\gamma=\mu,\qquad
 \sum_{t_\gamma<0}t_\gamma=-\mu,\qquad
 \frac1d\sum_{\gamma\in\Omega}|t_\gamma|=2h .  \tag{5}
\]

Apply [C1028 v5, (1)](Yin_C_G1028_v5.md#statement) with its variables \(x,y,h\) equal to \(D,1+\log(1+x),I_0\), respectively.
The full degree assumption holds at every power and \(\mu\le1\).
Thus
\[
   D\le\exp(c e^{8I_0})+c'e^{4I_0}(1+\log(1+x)).
\]
By (4), \(e^{8I_0}=o(\log D)\), so the first term is \(D^{o(1)}\) and \(e^{4I_0}=o(\sqrt{\log D})\).
Thus \(1+\log(1+x)\gg D/\sqrt{\log D}\), which gives
\[
   \log x\ge\sqrt D  \tag{6}
\]
eventually.
We shall use only this lower bound on \(\log x\).

<a id="rows"></a>
## An exact relation inside the compressed exponent box

Put
\[
 f=\frac E{pC}-\frac R{pP},\qquad H=\mu+I(f),\qquad
 k=e^{4H},\qquad L=\log(3d(1+x)).
\]
Since \(P,C\) are nonzero modulo \(p\), the congruence gives the equality of rational functions required in [C1028 v3, (1)](Yin_C_G1028_v3.md#statement).
By (2) there, \(H\le I_0+1+\log3\), hence \(k^2=o(\log D)\).
Use (3) there at precision \(1/2\), for the same \(P,p\).
The resulting \(f_*=U_*/V_*\) has a simple pole of residue \(\gamma/p\) at each \(\gamma\in\Omega\) by [the recovered integral pair](Yin_C_G1028_v3.md#precision).
Indeed the coprime presentation has denominator \(PC_*\) and numerator \(Y_*\) with \(pY_*(\gamma)=\gamma P'(\gamma)C_*(\gamma)\).
Here \(C_*(\gamma)\ne0\) since all roots of \(P\) have positive height.

Use the integral rows \(U_*,V_*\) before common division.
Shift both by the same monomial so that their exponents are in \([0,N]\).
Writing \(\ell\) for the sum of absolute coefficients, we have
\[
 \begin{gathered}
 N=d(1+x)\exp(c_1 k^2)(2L)^{c_1 k},\qquad
   \log\big(\ell(U_*)+\ell(V_*)\big)\ll k^2,\\
 \operatorname{supp}U_*\cup\operatorname{supp}V_*
   \subseteq b_0+\{w\cdot v:v\in\mathbb Z^n,\ \|v\|_\infty\le R_0\},
 \qquad n,\log(2R_0)\ll k,
 \end{gathered}  \tag{7}
\]
where \(c_1\) is absolute, \(b_0\in\mathbb Z\), \(w\in\mathbb Z^n\) and \(n,R_0\) are positive integers.
The total number \(q_0\) of terms, counting each row separately, is at most \(\exp(O(k^2))=D^{o(1)}\) by integrality.

Set \(\partial=X\,d/dX\) and \(l=\operatorname{ord}_P V_*\ge1\).
The simple pole gives \(\operatorname{ord}_P U_*=l-1\).
At \(\gamma\) use \(X=\gamma e^t\), so the quotient has leading term \(1/(pt)\).
Comparing the first nonzero Taylor coefficients of the two rows as in [C1028 v3, (9)](Yin_C_G1028_v3.md#rows) gives
\[
   \partial^l V_*(\gamma)=p\,l\,\partial^{l-1}U_*(\gamma)\ne0 .
\]
If \(V_*\) has \(s\) terms, then \(l<s\).
Otherwise its first \(s\) Euler derivatives starting with order zero vanish at \(\gamma\), and the matrix of the powers of its distinct exponents from order zero to \(s-1\) is invertible by polynomial interpolation.
This would force every term to vanish at \(\gamma\ne0\).

Partition the labelled terms of \(\partial^l V_*(\alpha)-p\,l\,\partial^{l-1}U_*(\alpha)\) into minimal nonempty vanishing sublists by successive removal.
At least one meets both rows since each row evaluates to a nonzero number.
Fix one such sublist.
Let \(B\) consist of its terms from \(\partial^l V_*\) and \(A\) of the corresponding terms from \(l\,\partial^{l-1}U_*\), with the factor \(-p\) removed.
Terms at a common exponent in different rows have separate labels.
Every nonempty selection within one row is nonzero at \(\alpha\) by minimality, and the same holds at every conjugate by rationality.
We have
\[
 \begin{gathered}
 B(\gamma)=pA(\gamma)\ne0\quad(\gamma\in\Omega),\qquad
 q=|\operatorname{supp}A|+|\operatorname{supp}B|\le q_0,\\
 J=\log\big(2\ell(A)+2\ell(B)\big)
 \ll k^2+\log(2q_0)+q_0\log(2N)=x^{o(1)} .
 \end{gathered}  \tag{8}
\]
Each Euler derivative multiplies a term by its exponent.
Thus the box in (7) contains both supports, and the lengths increase by at most a factor \(l N^l\) in passing from the original rows to \(A,B\).
For the last estimate, \(\log(2N)\ll L+k^2+k\log(2L)\), where \(L=D+\log(1+x)+\log3\).
By (6), \(D\le(\log x)^2\), so the bound in (8) holds even for unrestricted growth of \(x\).

<a id="span"></a>
## Controlling the actual span of the relation

Let \(W\) be the diameter of the union of the supports of \(A,B\).
We claim
\[
   x-J\le Wh\le(q-1)(x+J).  \tag{9}
\]
The product over \(\Omega\) of the values of any integer Laurent polynomial is an integer since it is the field norm of an algebraic integer.
Its absolute value is unchanged by any monomial shift since \(\alpha\) is a unit.
Thus \(\prod_\gamma |B(\gamma)|\ge p^d\), by (8) and the nonzero norm of \(A(\alpha)\).
Shifting \(B\) to minimum exponent zero bounds the same product by \(\exp(dJ+W\mu)\) using (5).
This gives the lower bound and shows \(W>0\) eventually.

For the other direction we give the unit gap argument of [C1028 v4, (8)](Yin_C_G1028_v4.md#subsum) with the actual labelled sums.
For attribution see [Len99a, author copy, Proposition 2.3, p. 270](../audits/literature/Len99a/readme.md) and the sum over cuts in [AD22, author manuscript, proof of Proposition 3.3, p. 8](../audits/literature/AD22/Yin_U001.md#lacunary).
At a consecutive gap \(u<v\) of the union, retain all terms through \(u\) in \(B-pA\).
The value of this prefix at any conjugate is nonzero by minimality and equals the negative of the remaining sum.
For \(t_\gamma\ge0\) its modulus is at most \(\exp(x+J+u t_\gamma)\) from the prefix.
For \(t_\gamma<0\) it is at most \(\exp(x+J+v t_\gamma)\) from the remaining sum.
The absolute norm is at least one, so (5) gives \((v-u)h\le x+J\).
Summing over at most \(q-1\) gaps proves (9).

<a id="approximation"></a>
## Approximating all exponents of one row

Let \(a_0=\min\operatorname{supp} A\) and \(F=X^{-a_0}A=\sum_i c_i X^{e_i}\) with \(0\le e_i\le W\).
Our first aim is
\[
   \frac1d\sum_{\gamma\in\Omega}\log^-|F(\gamma)|=o(x).  \tag{10}
\]
Put \(\eta=D^{-2a_*-5}\) and \(Q=\lceil1/\eta\rceil\).
Use simultaneous approximation of the \(e_i/W\) with one denominator \(T\).
For attribution see [EPF26, Lecture 10, PDF p. 8](../audits/literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution).
For \(s=|\operatorname{supp}F|\), divide \([0,1)^s\) into \(Q^s\) half-open cubes of side \(1/Q\).
Two of the fractional part vectors of \(j(e_i/W)_i\), \(0\le j\le Q^s\), lie in one cube.
Subtract the vector with smaller index from the other and let \(T\) be the difference of the indices to get
\[
   1\le T\le Q^q,\qquad
   |Te_i/W-b_i|<1/Q,\qquad 0\le b_i\le T
\]
with integers \(b_i\), including \(b_i=0\) at \(e_i=0\).
Here \(\log T\ll q\log D=D^{o(1)}\), so \(T=x^{o(1)}\) by (6).
Since \(h\le1\), (8)–(9) give \(W\ge x/2\) eventually.
It follows that \(T^2=o(\eta W)\).

Choose an integer \(M\) nearest to \(W/T\).
Since \(W/T\to\infty\), we have \(M\ge1\) eventually.
For the integers \(r_i=e_i-Mb_i\) we get
\[
 |r_i|\le\eta W/T+T/2\le2\eta W/T,\qquad TM\le2W .
\]
In \(K=\mathbb Q(\alpha)\) define
\[
   G(Y)=\sum_i c_i\alpha^{r_i}Y^{b_i},\qquad
   H_1=J+4\eta Wh/T .
\]
Then \(\deg G\le T\), \(G(\alpha^M)=F(\alpha)\ne0\) and \(G(0)\ne0\).
Indeed when \(b_i=0\) we have \(r_i=e_i\), so the constant coefficient is a nonempty subsum of \(F(\alpha)\).
Its nonvanishing follows from the minimality in [the choice of the rows](#rows).

<a id="roots"></a>
## Summing the heights and discriminants of the auxiliary roots

For each embedding \(\sigma\) of \(K\), the logarithm of the sum of absolute coefficients of \(\sigma G\) is at most
\[
   J+(2\eta W/T)\big|\log|\sigma\alpha|\big|.
\]
Its mean is at most \(H_1\) by (5).
The same nonnegative upper bound controls \(\log^+|\sigma G(0)|\).
All coefficients of \(G\) are algebraic integers, since \(\alpha\) is a unit.
Thus, listing the roots \(\zeta\) of \(G\) with multiplicity,
\[
   h_{\rm abs}(G(0))\le H_1,\qquad
   \sum_\zeta h_{\rm abs}(\zeta)\le H_1 .  \tag{11}
\]
For the second inequality use [the sum of root heights in C944 v5](Yin_C_G0944_v5.md#minor) in a splitting field over \(K\).
At a finite place the leading modulus times \(\prod_\zeta\max(1,|\zeta|_v)\) equals the maximum of the coefficient moduli and is at most one.
Multiplicativity of the maximum follows by scaling each factor to have maximum one and multiplying the nonzero reductions.
At infinity the logarithm of the corresponding product including the leading modulus is the circle integral by the [root formula](#statement), bounded above by the logarithm of the coefficient sum.
On averaging over all places the leading coefficient cancels by the product formula.
This proves (11), also with an empty root list for constant \(G\).

For each listed root put \(K_\zeta=K(\zeta)\) and \(z_\zeta=\alpha^M/\zeta\).
The two nonzero values \(G(0)\) and \(G(\alpha^M)\) ensure \(z_\zeta\ne0,1\).
We have
\[
 \begin{aligned}
 d_{K_\zeta}&\le dT,&
 \delta_{K_\zeta}&\le D+2\mu+\log T+2T h_{\rm abs}(\zeta),\\
 h_{\rm abs}(z_\zeta)&\le Mh+h_{\rm abs}(\zeta),&
 \rho_{K_\zeta}(z_\zeta)&\le2h_{\rm abs}(\zeta).
 \end{aligned}  \tag{12}
\]
Indeed (3) first gives \(\delta_K\le D+2(d-1)h\) over the rationals, and then applies in relative degree at most \(T\).
Since \(\alpha\) is a unit, the nonunit primes of \(z_\zeta\) are precisely those of \(\zeta\).
In particular, summing with multiplicities gives
\[
   \sum_\zeta\delta_{K_\zeta}
   \le T(D+2\mu+\log T)+2T H_1 .  \tag{13}
\]
The term from the root heights uses their sum in (11) only once.

<a id="first"></a>
## The first use of the asymmetric estimate

In a common splitting field over \(K\) we have
\[
   F(\alpha)=G(0)\prod_\zeta(1-z_\zeta).
\]
Take negative logarithmic parts at each embedding and use \(\log^-|ab|\le\log^-|a|+\log^-|b|\) for nonzero factors.
The embedding count in [the height conventions](#excess) gives
\[
 \frac1d\sum_{\gamma\in\Omega}\log^-|F(\gamma)|
 \le h_{\rm abs}(G(0))+\sum_\zeta
   \mathbb E_{K_\zeta}\log^-|1-\sigma z_\zeta| .
\]
This averaging uses the common extension only to factor the value at each embedding.
Apply (2) to each summand in its own \(K_\zeta\), with \(r=\lceil D\rceil\ge4\) eventually.
The sum of the heights in (12) is at most \(2Wh+H_1\), and the sum of the prime weights is at most \(2H_1\).
Equations (11)–(13) bound the left side by a constant times
\[
   H_1+\frac{Wh+H_1}{D}+D^3 H_1
   +D^{a_*}\big(T(1+D+\log T)^{a_*}+T H_1\big).
\]
Here \(Wh\le 2qx\) eventually, so \(Wh/D=o(x)\).
Also \(D^{a_*}T(1+D+\log T)^{a_*}=x^{o(1)}\) by (6) and the bound on \(T\).
Finally
\[
   D^{a_*}T H_1=D^{a_*}T J+4D^{a_*}\eta Wh
   \le x^{o(1)}+8D^{-a_*-5}qx=o(x).
\]
This absorbs the remaining terms, proving (10) uniformly in the allowed prime range.

For \(|t_\gamma|\le x/(4W)\), (8) gives
\[
 |F(\gamma)|=p^{-1}|\gamma^{-a_0}B(\gamma)|
   \le\exp(J-x+W|t_\gamma|)\le\exp(J-3x/4),
\]
since every exponent of \(X^{-a_0}B\) lies between \(-W\) and \(W\).
By (10) only \(o(d)\) roots satisfy this condition.
Reciprocity pairs the rest, so at least \(d/2-o(d)\) have \(t_\gamma>x/(4W)\ge h/(8q)\) by (9).
At most \(d/8\) roots have \(t_\gamma>8h\) by (5).
Hence at least \(d/4\) roots eventually satisfy
\[
   h/(8q)\le t_\gamma\le8h .  \tag{14}
\]

<a id="gap"></a>
## A common gap measured from the largest exponents

For \(F=A,B\) write \(n_F=\max\operatorname{supp}F\).
The offsets \(n_F-j\), \(j\in\operatorname{supp}F\), all have the form \(w\cdot v\) with the same \(w\) from (7) and with \(\|v\|_\infty\le2R_0\).
Define \(S_i=D^{10^i}\) for \(0\le i\le2n+1\).
Since \(n\ll k=o(\sqrt{\log D})\),
\[
   \log S_{2n+1}=10^{2n+1}\log D=D^{o(1)} .
\]
In particular every \(S_i\) is at least \(D\) and at most \(x^{o(1)}\) by (6).

At least one of the \(n+1\) intervals
\[
   (x/S_{i+1},x/S_i],\qquad i=0,2,\ldots,2n ,
\]
contains no \(h(n_F-j)\) from either row.
Otherwise choose one vector \(v\) per interval.
The \(n+1\) vectors in dimension \(n\) have a nontrivial integer dependence with coefficients of modulus at most \((2nR_0)^n\).
For a minimally dependent sublist of size \(a+1\), form the matrix with these vectors as columns and select \(a\) linearly independent rows.
The signed maximal minors give a nonzero kernel vector for these rows and hence for all rows, with entries bounded by \(a!(2R_0)^a\).
The logarithm of \((n+1)(2nR_0)^n\) is \(O(k^2)=o(\log D)\).
After applying \(v\mapsto h\,w\cdot v\), the value from interval \(i\) divided by that from interval \(i+2\) exceeds \(S_{i+2}/S_{i+1}\ge D^9\) for even \(i<2n\).
Thus the largest value with nonzero coefficient exceeds the sum of the absolute contributions of the smaller values, a contradiction.

Take \(S=S_i\) for an empty interval.
For \(F=A,B\) write
\[
 \begin{aligned}
 X^{-n_F}F(X)&=T_F(X)+U_F(X),\\
 T_F(X)&=\sum_{h(n_F-j)\le x/S^{10}} [X^j]F\,X^{j-n_F}.
 \end{aligned}
\]
The sum runs over the indicated exponents of \(F\).
It includes the leading term, so \(T_F(\gamma)\ne0\) on \(\Omega\) by minimality.
Every term of \(U_F\) has \(h(n_F-j)>x/S\).
For each root \(\gamma\),
\[
   h_{\rm abs}(T_F(\gamma))\le H_2:=J+x/S^{10}.  \tag{15}
\]
Indeed \(T_F(\gamma)\) is integral and its positive logarithm at an embedding is at most \(J+(x/(hS^{10}))\log^-|\sigma\gamma|\).
Equation (5) gives mean \(h\) for the last logarithmic factor.

<a id="leading"></a>
## Approximating the prime at many exterior roots

Put \(\lambda=x/(100qS)\).
Since \(S\ge D\), \(S=x^{o(1)}\), \(q=D^{o(1)}\) and \(J=x^{o(1)}\), we have \(\lambda\to\infty\) and \(H_2=o(\lambda)\).
For either \(F\) the mean of \(\log^-|T_F(\gamma)|\) over all \(\gamma\in\Omega\) is at most \(H_2\) by (15) and the height of the inverse.
At most \(dH_2/\lambda=o(d)\) roots have \(|T_F(\gamma)|<e^{-\lambda}\).
Removing both exceptional sets from (14) leaves a set \(\mathcal G\) of at least \(d/5\) roots.

For \(\gamma\in\mathcal G\), all normalized exponents are nonpositive and \(t_\gamma>0\).
Thus for both rows
\[
 \begin{aligned}
 e^{-\lambda}\le |T_F(\gamma)|&\le e^J,\\
 |U_F(\gamma)|&\le\exp\big(J-xt_\gamma/(hS)\big)
   \le\exp\big(J-x/(8qS)\big).
 \end{aligned}
\]
Consequently \(\varepsilon_F(\gamma)=U_F(\gamma)/T_F(\gamma)\) has modulus at most \(e^{-10\lambda}\) on a tail, since \(x/(8qS)=25\lambda/2\) and \(J=o(\lambda)\).
Define on all of \(\Omega\)
\[
   u=n_B-n_A,\qquad
   Z(\gamma)=\gamma^u\,\frac{T_B(\gamma)}{T_A(\gamma)} .
\]
On \(\mathcal G\) equation (8) now gives
\[
   \frac{Z(\gamma)}p=
   \frac{1+\varepsilon_A(\gamma)}{1+\varepsilon_B(\gamma)}
   =1+O(e^{-10\lambda}).  \tag{16}
\]
Taking logarithms of moduli gives
\[
   u t_\gamma=x+\log|T_A(\gamma)|-\log|T_B(\gamma)|
   +O(e^{-10\lambda})=x+O(J+\lambda).
\]
Since \(\lambda=o(x)\) and \(0<t_\gamma\le8h\) on this set, \(u>0\) and
\[
   x/16\le uh\le Wh .  \tag{17}
\]

<a id="fibers"></a>
## Bounding the size of a fiber on the whole orbit

The evaluation of \(Z\) commutes with the Galois action on the roots, since its coefficients are rational and all denominators are nonzero.
The action is transitive by irreducibility.
For the orbit and degree conventions see [Mil22, Kea Books edition, Proposition 3.2, Theorem 3.10 and Remark 3.14, pp. 42–46](../audits/literature/Mil22/readme.md#finite-splitting-field).
Thus all fibers of \(Z\) on \(\Omega\) have the same size \(b\).
For a fiber \(\mathcal F\) let \(w_{\mathcal F}=\prod_{\gamma\in\mathcal F}\gamma\).
Its conjugates are products over fibers, so it has degree at most \(d/b\).
It is an algebraic unit of height at most \(bh\), so the total logarithmic measure of its minimal polynomial is at most \((d/b)bh=\mu\).

If \(b\ge d/10\), the [choice of \(\mu_0\)](#scale) forces \(h_{\rm abs}(w_{\mathcal F})=0\).
For any fixed \(\gamma\in\mathcal F\) and every \(\gamma'\in\mathcal F\), equality of the two values gives
\[
 \left(\frac{\gamma}{\gamma'}\right)^u
   =\frac{T_A(\gamma)T_B(\gamma')}{T_B(\gamma)T_A(\gamma')},
 \qquad
 u h_{\rm abs}(\gamma/\gamma')\le4H_2
\]
by (15).
Multiplying over \(\gamma'\) and taking heights yields
\[
   buh=h_{\rm abs}\big((\gamma^b/w_{\mathcal F})^u\big)
   \le4bH_2 .
\]
The equality follows by subadditivity in both directions with the factor of height zero.
This contradicts (17), since \(H_2=o(x)\).
We conclude \(b<d/10\).

<a id="second"></a>
## The second use of the asymmetric estimate

There are at least \(|\mathcal G|(|\mathcal G|-b)\ge d^2/50\) ordered pairs in \(\mathcal G^2\) with different \(Z\)-values.
The different values force distinct roots, and since both are exterior, neither is the inverse of the other.
Partition all ordered pairs of distinct noninverse roots with different \(Z\)-values into Galois orbits.
There are at most \(d^2\) pairs altogether, so one orbit has at least a fraction \(1/50\) in \(\mathcal G^2\).
By transitivity on \(\Omega\) we may choose a representative \((\alpha,\beta)\) of that orbit with the original first root \(\alpha\).
Put
\[
   K_2=\mathbb Q(\alpha,\beta),\qquad
   z=Z(\alpha)/Z(\beta)\ne0,1 .
\]
The complex embeddings of \(K_2\) give the chosen orbit of ordered pairs with uniform weight.
Indeed every embedding extends to the splitting field of \(P\), where its extension permutes the roots, and the two images determine the embedding on \(K_2\).
On the selected fraction, (16) gives \(|1-\sigma z|\ll e^{-10\lambda}\), whence
\[
   \mathbb E_{K_2}\log^-|1-\sigma z|\gg\lambda .  \tag{18}
\]

Apply (3) successively to \(\alpha\) and \(\beta\), each of absolute height \(h\) and of degree at most \(d\) at its adjunction.
Using (15) and (17) gives
\[
 \begin{aligned}
 d_{K_2}&\le d^2,& \delta_{K_2}&\le2D+4\mu,\\
 h_{\rm abs}(z)&\le2uh+4H_2\ll qx,& \rho_{K_2}(z)&\le8H_2 .
 \end{aligned}
\]
For the last bound \((\alpha/\beta)^u\) is a unit.
Every nonunit prime of \(z\) occurs for one of the four values \(T_F(\alpha),T_F(\beta)\) with \(F=A,B\), each of prime weight at most \(2H_2\) in \(K_2\).

Now use (2) with \(r=\lceil S^2\rceil\).
It yields
\[
 \mathbb E_{K_2}\log^-|1-\sigma z|
   \ll qx/S^2+S^6(J+x/S^{10})+S^{2a_*}D^{a_*}
   =o(\lambda).
\]
Indeed after division by \(x/(qS)\) the contributions involving \(x\) are \(O(q^2/S+q/S^3)=o(1)\).
The remaining terms are \(x^{o(1)}\) before division, whereas \(\lambda=x^{1-o(1)}\).
This contradicts (18).
We have excluded every sequence with the divergent deficit in (4), proving the absolute additive bound (1).

<a id="sources"></a>
## Dependence on the height estimates and range of the conclusion

Both uses of (2) rely on [ND26 U001, §2, pp. 5–10](../audits/literature/ND26/Yin_U001.md#conclusion) at the [scope of R2337](../audits/reviews/Yin_R_G2337_v1.md#uniformity-and-evidence-limits).
The [covering bound in that inspection](../audits/literature/ND26/Yin_U001.md#approximation) suffices independently of the unchecked attribution for the sharper bound on p. 7.
The [two Witt steps on pp. 8–9](../audits/literature/ND26/Yin_U001.md#witt) use the [mathematical transcription in Ser26 U001](../audits/literature/Ser26/Yin_U001.md#chain).
In the proof by contradiction of Lemma 2.3, the first family clears the auxiliary polynomials on \(T_0\), giving decay on \(T_1\).
Elimination bounds the first coordinate there, so the second family clears the constant one on \(T_1\), forcing \(\pi(1)=0\) for a unital map.
The [range specialization](../audits/literature/Ser26/Yin_U001.md#parameters) and both steps use [Ser26, commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](../audits/literature/Ser26/readme.md#edition), specifically [WittVanishing.inVanishingRange_of_pow_mul_le, Range.lean, lines 324–327](../literature/pdf/Ser26/src--New--WittVanishing--Range.lean) and [WittVanishing.Atlas.exists_vanishingChain, Main.lean, lines 166–169](../literature/pdf/Ser26/src--New--WittVanishing--Main.lean).
The [verification evidence](../audits/literature/Ser26/Yin_U001.md#verification) and [R2334](../audits/reviews/Yin_R_G2334_v1.md#evidence-for-the-external-theorems) rely on the [reported build and external checks](../audits/literature/Sut26b/readme.md#edition), the fidelity and release correspondence of the export and the checkers' trusted foundations.
Both declarations are intermediate results outside the direct challenge targets.
[J218](../computations/programs/Yin_J_G0218/readme.md#results) traces references without type checking.
I have used these inputs at their recorded scope without rebuilding the formalization, replaying kernels or independently verifying the underlying vanishing theorem.

The [relative basis bound and root sum](Yin_C_G0944_v5.md#decision-projective-ramification) enter at the [scope of R2358](../audits/reviews/Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4).
The [compression](Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) and [prime estimate](Yin_C_G1028_v5.md#decision-degree-and-prime-in-the-signed-cost) retain their recorded source qualifications, including the [statement-level use of Vou96, Corollary 2, p. 4](../audits/literature/Vou96/Yin_U001.md#height).
In the [coset input to the prime estimate](Yin_C_G1028_v4.md#decision-multiplicities-and-cosets), [R3296](../audits/reviews/Yin_R_G3296_v1.md#evidence-and-limits) checked the two arguments used from C147 v199 directly, with the earlier digest in R1473 still unmatched.

For the application to records let \(\mathfrak m_j\) be the least positive total logarithmic measure through degree \(j\) over all nonzero integer polynomials.
If \(\mu=\mathfrak m_d<\mathfrak m_{d-1}\) and \(\mu\to0\) along monic minimizers, the [record reduction in C1028 v1](Yin_C_G1028_v1.md#support) gives \(d\to\infty\), irreducibility, reciprocity, \(P(0)=1\) and full power degrees on a tail.
This uses [Smy71, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) with the [coefficient qualification](../audits/literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) and the [norm descent checked in R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
Eventually \(\mu\le\mu_0\), giving the asserted application.
The argument uses the common exponent box specifically in [the choice of the gap](#gap).
For example, the numerical bound \(q=D^{o(1)}\) permits \(q=\lceil(\log D)^2\rceil\).
Extending the same scales to \(2q+1\) would then give \(\log S_{2q+1}=10^{2q+1}\log D\gg D\), beyond what (6) alone can absorb.
The estimate supplies no construction of a correction of small cost and leaves the unrestricted positive Mahler gap open.

## Assessment history

### Decision all-primes-for-the-signed-integral

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:48 |
| status | proved |
| reason | I accept (1) after R3314 and R3315 at the external evidence levels in the source section. The additive form of the proposed failure forces the prime into the range handled by both applications of the asymmetric estimate. The first uses individual fields of the auxiliary roots, charging their total height before multiplication by the degree bound. The common exponent box gives an empty interval with the required scale. Products over the large fibers have degree at most ten, so small positive measure excludes them without strict minimality. The second application compares two distinct images and removes the prime. The two Witt inputs retain their reported external verification assumptions. No independent kernel replay is asserted. The result gives no opposing upper construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v7](#statement) | Signed logarithmic cost for every prime above the degree, for sufficiently small positive measure and full power degrees, with arbitrary cyclotomic multiplicities and integral Laurent coefficients. |
| argument | [Complex distances](#excess) | Asymmetric excess and separate discriminants in the fields of the auxiliary roots. |
| argument | [Failure scale](#scale) | Choice of the measure threshold and the size of the prime under failure. |
| argument | [Compressed rows](#rows) | Prescribed leading coefficient, nonvanishing selections and the same exponent box. |
| argument | [Combined span](#span) | Integer norm and consecutive gaps after selection. |
| argument | [One row](#approximation) | Approximation, rounding and the polynomial over the original number field. |
| argument | [Height sum](#roots) | Individual root fields counted with multiplicity. |
| argument | [First application](#first) | Negative logarithmic parts at all embeddings and the exterior root count. |
| argument | [Generator scales](#gap) | Dependence of one vector per occupied interval and the common gap. |
| argument | [Leading terms](#leading) | Simultaneous approximation on a positive proportion of the orbit. |
| argument | [Images](#fibers) | Fiber products and the exclusion at bounded degree. |
| argument | [Second application](#second) | Pair field and contradiction using the ratio of two leading expressions. |
| argument | [Evidence and limits](#sources) | External verification scope and application to shrinking records. |
| dependency | [C1028 v5](Yin_C_G1028_v5.md#statement) | Quantitative degree and prime comparison. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#statement) | Compression preserving the residue at every original root. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#precision) | Original orbit and compressed rows before division. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#rows) | Leading derivative identity. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#subsum) | Width of a minimal relation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Local weights. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#nd26-u001) | Asymmetric inequality and parameter exponent. |
| dependency | [C901 v624](Yin_C_G0901_v624.md#excess) | Decomposition including complex distances. |
| dependency | [C944 v5](Yin_C_G0944_v5.md#discriminants) | Relative field estimate. |
| dependency | [C944 v5](Yin_C_G0944_v5.md#minor) | Root height sum. |
| dependency | [Gent21](../audits/literature/Gent21/Yin_U001.md#normalized-algebraic-square-norm) | Counting embeddings. |
| dependency | [AD22](../audits/literature/AD22/Yin_U001.md#lacunary) | Consecutive cuts. |
| dependency | [../audits/literature/EPF26/readme.md](../audits/literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Simultaneous approximation. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity over the rationals and extension to the splitting field. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#conclusion) | Inspected scope of the estimate. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#approximation) | Covering bound at the inspected strength. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#witt) | Two steps used in the proof. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#chain) | Transcription of the needed vanishing steps. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#parameters) | Range specialization. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | Scope of the existing verification. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Individual degree lower bound at statement level. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict records and all positive powers. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity for small units. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Scope of the coefficient argument. |
| support | [R2337](../audits/reviews/Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | Uniformity and limits for the asymmetric estimate. |
| support | [../audits/literature/Ser26/readme.md](../audits/literature/Ser26/readme.md#edition) | Recorded source revision. |
| support | [R2334](../audits/reviews/Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | Evidence for the external steps. |
| support | [../audits/literature/Sut26b/readme.md](../audits/literature/Sut26b/readme.md#edition) | Reported checks at the cited release. |
| support | [../computations/programs/Yin_J_G0218/readme.md](../computations/programs/Yin_J_G0218/readme.md#results) | Reference tracing only. |
| support | [R2358](../audits/reviews/Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | Scope of the relative field calculation. |
| support | [R3296](../audits/reviews/Yin_R_G3296_v1.md#evidence-and-limits) | Direct check of the analytic denominator and entropy estimates. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Degree descent at strict records. |
| review | [R3314](../audits/reviews/Yin_R_G3314_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3315](../audits/reviews/Yin_R_G3315_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-primes-for-the-signed-integral)
