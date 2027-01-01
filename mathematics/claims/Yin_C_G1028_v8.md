---
author: Yin
---

# Integer leading coefficients of a rational function on a small orbit

<a id="origin"></a>
## Which restrictions on the other poles and on the coefficient field are needed?

On 1 January 2027 UTC I developed this bound for Sheng Yin in [S94](../strategies/Yin_S_G0094.md#degree) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [two estimates at conjugates in C1028 v7](Yin_C_G1028_v7.md#excess) suggest asking how large an integer value can be attained on an orbit by a quotient of bounded joint height.
I separate the two estimates from the choice of a prime and the compression of the pole set.
I use the exponent generators in both estimates and apply rational descent to the leading terms before differentiating inside short blocks.
This permits arbitrary orders, other poles and coefficient fields.
I retain the [external evidence limits for the asymmetric height inequality](Yin_C_G1028_v7.md#sources).

<a id="statement"></a>
## The coefficient in a local multiplicative coordinate

Use natural logarithms and the [circle normalization of Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial count multiplicities in the total logarithmic Mahler measure
\[
  m\left(b\prod_i(X-z_i)\right)
       =\log|b|+\sum_i\log^+|z_i|
       =\int_{\mathbb T}\log\left|b\prod_i(X-z_i)\right|\,d\nu .
\]
Here \(\log^+x=\log\max(1,x)\) for \(x\ge0\), \(\log^-x=\log^+(1/x)\) for \(x>0\), and \(\nu\) is probability arclength.
The [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) uses [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
A monomial shift of a Laurent polynomial leaves the integral unchanged.

There are absolute constants \(0<\mu_0\le1\) and \(C>0\) with the following property.
Let \(\alpha\) be an algebraic unit of degree \(d\), with monic minimal polynomial \(P\), orbit \(\Omega\), and \(0<\mu=m(P)\le\mu_0\).
Let \(F,G\) be nonzero Laurent polynomials over any number field \(K\).
Write
\[
 \begin{split}
 H=T(F,G)=\frac{1}{[K:\mathbb Q]}
    \left(\sum_{\sigma:K\hookrightarrow\mathbb C}
       \int_{\mathbb T}\log\max(|F^\sigma|,|G^\sigma|)\,d\nu
     +\sum_{\mathfrak p}\log\max(\|F\|_{\mathfrak p},\|G\|_{\mathfrak p})\right).
 \end{split}
\]
The finite maximum is over coefficients with \(|z|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}(z)}\) for \(z\ne0\) and zero at zero.
We use the [pair height, product formula and extension convention of C904 v313](Yin_C_G0904_v313.md#places).
In particular \(H\ge0\) by using the leading coefficient of one member.

Assume that for an integer \(a\), a positive integer \(m\ge2\) and a single \(c\in\{m,-m,1/m,-1/m\}\),
\[
             \lim_{t\to0} t^{-a}\frac{F(\gamma(1+t))}{G(\gamma(1+t))}
                         =c \qquad(\gamma\in\Omega).                 \tag{1}
\]
The values at all roots refer to the same pair \(F,G\) over \(K\).
Then
\[
 \boxed{\quad
     \log(2+\log m)
        \le C\big(\log(2+\log d)+\exp(C e^{4H})\big).
 \quad}                                                               \tag{2}
\]
This includes the value of the quotient itself at \(a=0\) and the coefficient of a pole at \(a<0\).
For \(K=\mathbb Q\) it suffices to check (1) at \(\alpha\).
No assumption on the degrees of positive powers of \(\alpha\) or any of the other poles is needed.

In particular for each fixed \(\delta>0\), if
\(\log\log m\ge(\log d)^\delta\) and \(d\to\infty\), then
\[
             \boxed{\quad H\ge\tfrac14\log\log\log d-O_\delta(1).\quad} \tag{3}
\]
For \(P\) reciprocal with \(P(0)=1\), let \(p>d\) be prime and \(D_0\) any product of cyclotomic polynomials, with either sign, repeated factors allowed.
For any \(E\in\mathcal O_K[X^{\pm1}]\) satisfying
\(PE\equiv D_0(dP-XP')\bmod p\mathcal O_K[X^{\pm1}]\) the same lower bound (3) holds for
\[
                     H_E=\mathbb E_\sigma
                        \int_{\mathbb T}\log^+
                          \left|\frac{E^\sigma}{pD_0}\right|\,d\nu     \tag{4}
\]
when \(\log\log p\ge(\log d)^\delta\).
The average includes every complex embedding with equal weight.
The implied constant is independent of \(K\) and of the auxiliary orders and multiplicities.

<a id="integer"></a>
## Integer values of sparse rational expressions

We use a bound in which the width of the support does not appear.
Write \(h=h_{\rm abs}(\alpha)=\mu/d\) and \(D=1+\log d\), using the [absolute height of Smy08, arXiv v2, Sections 1–4](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Choose \(\mu_0\) strictly below the least positive total measure of a monic integer polynomial of degree at most ten.
Such a choice exists since below measure one the root formula bounds each coefficient in degree \(j\le10\) by \(2^j e\), and \(X-2\) gives a positive example of measure below one.
In particular \(d>10\).

Consider nonzero integral Laurent polynomials \(A,B\) with
\[
     B(\alpha)=m A(\alpha)\ne0,\qquad
     \log(2\ell(A)+2\ell(B))\le J,\qquad J\ge1 ,
\]
where \(\ell\) is the sum of absolute coefficient values.
Suppose both supports together lie in a translate of
\[
       \{w\cdot u:u\in\mathbb Z^n,\ \|u\|_\infty\le R\},
          \qquad w\in\mathbb Z^n,\qquad 1\le n\le k,\quad
          1\le R\le e^k,\quad k\ge2 ,
\]
with \(n,R\) integers.
We will prove
\[
 \boxed{\qquad \log(2+\log m)
          \ll \log(2+J)+\log(2+D)+e^{20k} .\qquad}                    \tag{5}
\]
The estimate is uniform even when \(d\) is bounded.
We will use it on a rational relation obtained from (1).
First we prove (5) with no assumption that a relation comes from rational descent.

<a id="parameters"></a>
## The scales when the proposed bound fails

Suppose (5) fails and take a sequence along which the ratio of its left side to its right side tends to infinity.
Put \(x=\log m\).
Then \(x\to\infty\), and
\[
          \log(2+J)+\log(2+D)+e^{20k}=o(\log x).                     \tag{6}
\]
Partition the terms of \(B(\alpha)-mA(\alpha)\), counted with distinct labels from the two rows, into minimal nonempty vanishing sublists.
Some sublist uses both rows since \(A(\alpha)\ne0\).
Replace the rows by the corresponding selections, retaining the notation \(A,B\).
The selected parts are nonzero at every conjugate by minimality and irreducibility.
These facts apply also to any nonempty subsum within either row.

Write \(q\) for the combined count of terms, so \(2\le q\le 2(2R+1)^n\) and \(\log q\ll k^2\).
Let \(W\) be the diameter of the combined support after the selection.
We have
\[
             x-J\le W h\le(q-1)(x+J).                                \tag{7}
\]
Indeed shifting the minimum exponent in \(B\) to zero multiplies its value by a unit.
The resulting norm in absolute value is at least \(m^d\), by the defining equality, and at most \(\exp(dJ+W\mu)\) by bounding the values at all conjugates.
For the upper bound apply the [consecutive gap argument of C1028 v4](Yin_C_G1028_v4.md#subsum) to the selected relation.
For a cut at a gap \(b-a>0\), normalize the suffix to start at zero.
It gives a nonzero algebraic integer by minimality and has modulus at most \(e^{J+x}\) at roots of modulus at most one.
On the other roots, using the prefix gives at most \(e^{J+x}|\gamma|^{a-b}\).
Its norm gives \((b-a)h\le J+x\).
Summing at most \(q-1\) such bounds proves (7).
In particular \(W>0\) on a tail.

Define
\[
     L=(e^{-20k}\log x)^{1/10},\qquad S_0=\exp\big((k+1)^3 L\big),
     \qquad S_i=S_0^{10^i}\quad (0\le i\le2n+1).
\]
Here \(L\to\infty\).
In particular \(\log q=o(\log S_0)\), and \(k^j=o(\log x)\) for every fixed \(j\ge1\).
We have
\[
     \log S_{2n+1}\ll e^{20k} L=o(\log x)
\]
since \(10^{2n+1}(k+1)^3\ll e^{20k}\).
Thus \(S_i,D,J,q\le x^{o(1)}\) simultaneously throughout this range of indices.
In the following bounds a fixed power of any of these quantities is still at most \(x^{o(1)}\).

<a id="inputs"></a>
## Heights at the auxiliary roots

We use [Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, p. 6](../audits/literature/ND26/Yin_U001.md#nd26-u001) in the form [C1028 v7, (2)](Yin_C_G1028_v7.md#excess).
For a number field \(M\), put \(d_M=[M:\mathbb Q]\), \(\delta_M=d_M^{-1}\log|\operatorname{disc}M|\) and
\[
       \rho_M(z)=d_M^{-1}\sum_{\operatorname{ord}_{\mathfrak p}z\ne0}
                                                              \log\mathrm N\mathfrak p .
\]
Write \(\mathbb E_M\) for the uniform mean over its complex embeddings.
For \(z\in M\setminus\{0,1\}\) and an integer \(r\ge4\), with \(a_*=32^{18}\),
\[
 \mathbb E_M\log^-|1-\sigma z|
     \ll \frac{h_{\rm abs}(z)}r + r^3\rho_M(z)
       + r^{a_*}\big((1+\log d_M)^{a_*}+\delta_M\big).                 \tag{8}
\]
Only the infinite part of the excess is needed, using [the decomposition in C901 v624, (7)](Yin_C_G0901_v624.md#excess).
Use [BGH21, arXiv v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) for the absolute height conventions.
Thus \(\rho_M(z)\le2 h_{\rm abs}(z)\) and \(\mathbb E_M\log^-|\sigma z|\le h_{\rm abs}(z)\), by the product formula applied to the two heights of \(z,1/z\).
We also use [C944 v5, (5)](Yin_C_G0944_v5.md#discriminants) on the power basis for \(M(\xi)\) over \(M\), giving
\[
             \delta_{M(\xi)}\le \delta_M+\log b+2(b-1)h_{\rm abs}(\xi),
                  \qquad b=[M(\xi):M].                                \tag{9}
\]
The projective coefficient height of the basis is exactly \((b-1)h_{\rm abs}(\xi)\) by taking local maxima.
These estimates apply to nonintegral \(\xi\).
The [two Witt steps](../audits/literature/ND26/Yin_U001.md#witt) in (8) use the [transcription and evidence for Ser26](../audits/literature/Ser26/Yin_U001.md#chain) at the [verification limits of C1028 v7](Yin_C_G1028_v7.md#sources).
I do not infer a new independent verification of the full vanishing theorem from these applications.

<a id="row"></a>
## A row estimate using the generators

Let \(A_0=X^{-a_0}A=\sum_i c_i X^{e_i}\) with \(a_0\) the least exponent in \(A\).
We first prove
\[
              \frac1d\sum_{\gamma\in\Omega}
                              \log^-|A_0(\gamma)|=o(x).               \tag{10}
\]
The argument adapts [the approximation of a row in C1028 v7](Yin_C_G1028_v7.md#approximation).
Here \(e_i=w\cdot u_i\) with \(\|u_i\|_\infty\le 2R\), since the common translation cancels.
Take \(\eta=S_0^{-a_*-6}\), \(M_0=\lceil 2nR/\eta\rceil\).
There is an integer \(1\le T\le M_0^n\) with every entry of \(Tw/W\) at distance at most \(1/M_0\) from an integer.
Indeed divide the unit cube in \(n\) dimensions into \(M_0^n\) half-open equal boxes and compare the fractional parts of the first \(M_0^n+1\) multiples of \(w/W\).
Thus the distance of each \(T e_i/W\) from an integer \(b_i\) is at most \(\eta\).
This use of the generators gives
\[
      \log T\ll n\big(\log(2nR)+a_*\log S_0\big)
                       \ll e^{20k}L=o(\log x).
\]
We have \(0\le b_i\le T\) since \(0\le e_i\le W\) and \(\eta<1/2\) eventually.
Let \(M_1\) be the nearest integer to \(W/T\) and write
\[
              e_i=M_1 b_i+r_i,\qquad |r_i|\le2\eta W/T.
\]
Indeed the error is at most \(\eta W/T+T/2\), and \(T^2/\eta=x^{o(1)}\) while \(W\ge x-J\) by (7) and \(h\le1\).
In particular \(M_1\ge1\) eventually.

Over \(K_0=\mathbb Q(\alpha)\) set
\[
       U(Y)=\sum_i c_i\alpha^{r_i}Y^{b_i},\qquad
                   H_1=J+4\eta W h/T .
\]
The terms with \(b_i=0\) include the initial term and their sum is nonzero by minimality.
Also \(U(\alpha^{M_1})=A_0(\alpha)\ne0\).
For each embedding of \(K_0\), the logarithm of the sum of absolute coefficients is at most
\(J+(2\eta W/T)|\log|\sigma\alpha||\).
The mean of \(|\log|\sigma\alpha||\) is \(2h\) since \(\alpha\) is a unit.
By the [root height calculation of C944 v5](Yin_C_G0944_v5.md#minor),
\[
        h_{\rm abs}(U(0))\le H_1,\qquad
                         \sum_{\zeta:U(\zeta)=0}h_{\rm abs}(\zeta)\le H_1 .
\]
For the sum, count roots with multiplicity and work temporarily in a splitting field.
The root formula bounds the logarithm of the leading modulus plus the sum of positive root logarithms at each embedding by the logarithm of the coefficient length.
At finite places the corresponding product is the maximum coefficient modulus by multiplicativity of that norm, and is at most one by integrality.
The leading coefficient cancels by the product formula.
This also covers constant \(U\).

For each listed root put \(M_\zeta=K_0(\zeta)\), \(z_\zeta=\alpha^{M_1}/\zeta\).
The two nonvanishing values of \(U\) ensure \(\zeta\ne0\) and \(z_\zeta\ne0,1\).
By (9) first at \(\alpha\) and then at \(\zeta\),
\[
  \begin{split}
   d_{M_\zeta}&\le dT,\qquad
   \delta_{M_\zeta}\le D+2\mu+\log T+2T h_{\rm abs}(\zeta),\\
   h_{\rm abs}(z_\zeta)&\le M_1 h+h_{\rm abs}(\zeta),\qquad
                    \rho_{M_\zeta}(z_\zeta)\le 2h_{\rm abs}(\zeta).
  \end{split}
\]
In the last inequality \(\alpha\) is a unit at every finite prime.
Taking the negative logarithmic parts in
\(U(\alpha^{M_1})=U(0)\prod_\zeta(1-z_\zeta)\) gives an upper bound for the left side of (10) by
\(H_1+\sum_\zeta\mathbb E_{M_\zeta}\log^-|1-\sigma z_\zeta|\).
Indeed averages of each summand in the splitting field agree with its own mean by the field extension rule.
Apply (8) in these separate fields at \(r=\lceil S_0\rceil\).
Since \(T M_1\le 2W\) on a tail, the resulting bound is
\[
 \ll H_1+\frac{Wh+H_1}{S_0}+S_0^3H_1+
     S_0^{a_*}\big(T(1+D+\log T)^{a_*}+T H_1\big).
\]
All terms are \(o(x)\).
Indeed \(Wh\le 2qx\) eventually with \(q=S_0^{o(1)}\), while
\[
               S_0^{a_*} T H_1
                 = S_0^{a_*} T J+4 S_0^{-6}Wh=o(x)
\]
by (6) and the bounds on the scales.
In particular the sum of discriminants charges \(T H_1\) just once.
This proves (10).

<a id="separation"></a>
## Separating the leading terms

If \(|\log|\gamma||\le x/(4W)\), then
\[
 |A_0(\gamma)|=m^{-1}|\gamma^{-a_0} B(\gamma)|
             \le\exp(J-3x/4),
\]
since every exponent of \(X^{-a_0}B\) has modulus at most \(W\).
By (10) the fraction of these roots is \(o(1)\).
Also at most \(d/8\) roots have \(|\log|\gamma||>16h\), since the mean of the absolute logarithms is \(2h\).
By (7), \(x/(4W)\ge h/(8q)\) on a tail.
At least \(d/3\) conjugates therefore satisfy
\[
                         h/(8q)\le\log|\gamma|\le16h                 \tag{11}
\]
after possibly replacing \(\alpha\) by \(\alpha^{-1}\) and the two rows by \(A(1/X),B(1/X)\).
Indeed one sign accounts for at least half the remaining roots.
This replacement preserves (7), the box parameters, the nonvanishing of every selected subsum and the unit and degree assumptions.
We use \(\Omega\) for the resulting orbit.

For \(F=A,B\) let \(b_F\) be its largest exponent.
All offsets \(b_F-j\) in its support are \(w\cdot u\) with \(\|u\|_\infty\le2R\).
As in [the common gap argument of C1028 v7](Yin_C_G1028_v7.md#gap), at least one of the \(n+1\) intervals
\[
        (x/S_{i+1},x/S_i],\qquad i=0,2,\ldots,2n ,
\]
contains no \(h(b_F-j)\) from either support.
Indeed, selecting one such value and its integer vector per interval would give \(n+1\) vectors in dimension \(n\).
A minimal dependent subset gives a nontrivial integer dependence with coefficients bounded by \((2nR)^n\), by signed maximal minors on a maximal independent set of rows of the column matrix.
After applying \(u\mapsto h\,w\cdot u\), successive selected values in decreasing order have ratios exceeding \(S_0^9\).
Since \(\log((n+1)(2nR)^n)\ll k^2=o(\log S_0)\), the largest value with nonzero coefficient cannot be canceled.

Take \(S=S_i\) for an empty interval.
Write \(X^{-b_F}F=T_F+U_F\), with \(T_F\) retaining exactly the offsets satisfying \(h(b_F-j)\le x/S^{10}\).
It is nonempty and nonzero on the orbit.
All remaining offsets satisfy \(h(b_F-j)>x/S\).
The unit condition and the coefficient length bound give
\[
        h_{\rm abs}(T_F(\alpha))\le H_2=J+x/S^{10}.
\]
Indeed the exponent interval runs from at least \(-x/(hS^{10})\) to zero, so only negative root logarithms add to the coefficient bound and their negative parts have mean \(h\).

Put \(\lambda=x/(100qS)\).
Then \(\lambda\to\infty\) and \(H_2=o(\lambda)\) by (6) and \(\log q=o(\log S_0)\).
For each row, at most \(dH_2/\lambda=o(d)\) roots have \(|T_F(\gamma)|<e^{-\lambda}\).
Thus there is a set \(\mathcal G\) of at least \(d/4\) roots satisfying (11) and
\[
    e^{-\lambda}\le |T_F(\gamma)|\le e^J,\qquad
       |U_F(\gamma)|\le\exp(J-x/(8qS))\qquad(F=A,B).
\]
The bound on the omitted part follows by using the lower endpoint in (11).
Set \(u=b_B-b_A\), \(Z=X^u T_B/T_A\).
Since \(B(\gamma)=m A(\gamma)\), we obtain on \(\mathcal G\)
\[
                     Z(\gamma)/m=1+O(e^{-10\lambda}) .                \tag{12}
\]
Indeed \(J=o(\lambda)\) and division of each omitted part by the corresponding retained part costs at most \(e^\lambda\).
Taking logarithms of absolute values in (12), we have \(u\log|\gamma|\ge x-2(J+\lambda)-o(1)\ge x/2\) eventually.
It follows from (11) and the support that
\[
                            x/32\le uh\le Wh.                          \tag{13}
\]

<a id="ratio"></a>
## Two images of the same orbit

All fibers of \(Z\) on \(\Omega\) have a common size \(b\) by the transitive Galois action, since the ratio has rational coefficients and is defined on the entire orbit.
We use the [splitting field conventions of Mil22, 2022 edition, pp. 42–46](../audits/literature/Mil22/readme.md#finite-splitting-field).
We recall the argument of [C1028 v7 on large fibers](Yin_C_G1028_v7.md#fibers).
For a fiber \(\mathcal F\) the product \(w_{\mathcal F}\) of its elements has degree at most \(d/b\) since all its conjugates are products of fibers.
Its absolute height is at most \(bh\), so its total measure is at most \(\mu\).
If \(b\ge d/10\), the choice of \(\mu_0\) gives \(h_{\rm abs}(w_{\mathcal F})=0\).
Equality of \(Z\)-values gives \(h_{\rm abs}((\gamma/\gamma')^u)\le4H_2\) for \(\gamma,\gamma'\in\mathcal F\), by expressing that power as a ratio of two products of the four retained values.
Thus multiplication over \(\gamma'\) yields
\[
             buh=h_{\rm abs}((\gamma^b/w_{\mathcal F})^u)
                              \le4bH_2 ,
\]
contradicting (13).
Hence \(b<d/10\).

At least \(d^2/40\) ordered pairs of roots in \(\mathcal G^2\) have distinct values under \(Z\), by the bound \(|\mathcal G|(|\mathcal G|-b)\).
Some Galois orbit of ordered pairs with distinct images therefore has at least a fraction \(1/40\) in \(\mathcal G^2\).
Take a representative \((\gamma,\gamma')\), set \(M_2=\mathbb Q(\gamma,\gamma')\) and \(z=Z(\gamma)/Z(\gamma')\ne0,1\).
Its embeddings give the chosen orbit of pairs with equal weights, since their two images determine an embedding and every embedding extends to the splitting field.
By (12) we obtain \(\mathbb E_{M_2}\log^-|1-\sigma z|\gg\lambda\).

On the other hand, (9) applied twice and the unit property give
\[
   d_{M_2}\le d^2,\quad \delta_{M_2}\le2D+4\mu,\quad
          h_{\rm abs}(z)\le 2uh+4H_2\ll qx,\quad \rho_{M_2}(z)\le8H_2 .
\]
Every prime in the last sum occurs for at least one of the four retained values.
Apply (8) with \(r=\lceil S^2\rceil\).
The upper bound is
\[
           \ll qx/S^2+S^6 H_2+S^{2a_*}(1+D)^{a_*}=o(\lambda).
\]
Indeed \(q^2/S\) and \(q/S^3\) tend to zero and the remaining terms involving \(J,D\) are at most \(x^{o(1)}\).
This contradiction proves (5).

<a id="descent"></a>
## Preserving the leading coefficient in rational rows

We return to (1), changing the sign or inverting the quotient if needed to have \(c=m\).
These operations preserve \(H\), and inversion replaces \(a\) by \(-a\).
If the quotient is constant, (1) gives \(a=0\) and \(F=mG\).
Then \(H\ge\log m\) by the product formula bound for the single Laurent polynomial \(G\).
Hence suppose the quotient nonconstant.

Apply the [common box of C904 v309](Yin_C_G0904_v309.md#box).
It gives \(F/G=U/V\) over \(K\), with nonzero \(U,V\) supported on one set of \(s\) exponents in the box of (5), with parameters
\[
   2\le k\ll e^{4H},\qquad \log(2s)\ll k^2,\qquad
                   h_{\rm coeff}(U,V)\le2s H .                         \tag{14}
\]
We take \(k\) a sufficiently large absolute constant times \(e^{4H}\), so both \(n\) and \(\log(2R)\) are at most \(k\).
The projective coefficient height is calculated jointly, using local maxima of the coefficient moduli at all places.
Enlarge to a finite Galois field containing \(K\) and \(\Omega\), with no change in height.

For every field automorphism \(\tau\), (1) holds for \(U^\tau/V^\tau\) at every \(\gamma\in\Omega\).
Indeed the leading coefficients in the coordinate \(t\) are algebraic, and applying \(\tau\) at \(\tau^{-1}\gamma\) preserves the rational constant \(m\).
Let \(b\) be the minimum over \(\tau\) of the orders of \(V^\tau\) at \(\gamma\).
It is constant on the orbit since automorphisms permute the conjugate rows and act transitively on the roots.
Then the minimum for \(U^\tau\) is \(b+a\).
Both are nonnegative.
All the pairs of conjugate rows satisfy
\[
     \frac{\theta^{b+a}U^\tau(\gamma)}{(b+a)!}
          =m\,\frac{\theta^b V^\tau(\gamma)}{b!},
                            \qquad \theta=X\,d/dX .                    \tag{15}
\]
In fact for a polynomial or Laurent polynomial of order at least \(j\) in \(t\) the coefficient at \(t^j\) is \(\theta^j/j!\) evaluated at \(X=\gamma\), since \(\theta=(1+t)d/dt\).
If the orders are larger than the two minima, both sides vanish.
For each fixed \(\gamma\), some pair gives nonzero values on both sides.

Apply [C904 v309, (5)–(6)](Yin_C_G0904_v309.md#descent) to the concatenated coefficient vector in (14).
A basis of the span of its conjugate rows consists of integer pairs on the same supports, with logarithmic coefficient lengths bounded by
\[
              J_0\ll1+s^2(1+H),\qquad J_0\ge1 .
\]
Indeed the total number of entries and the rank are at most \(2s\), and each conjugate row has the same projective height.
The vanishing conditions up to the two minima and (15) are linear over the enlarged field.
Thus all these integral pairs satisfy them.
At \(\gamma=\alpha\) some basis pair has a nonzero right side, since otherwise the entire span would have zero right side.
Fix this pair \((U_0,V_0)\), whose orders at \(\alpha\) are exactly \(b+a,b\).
This use of descent requires no common order of the separate unreduced rows before taking the minima.

<a id="blocks"></a>
## Removing the effect of distant translates in the derivatives

The two orders are at most \(s-1\).
Otherwise the values of \(\theta^j\) of the corresponding row at \(\alpha\) would vanish for \(0\le j<s\), contradicting the invertibility of the matrix formed by the powers, starting at zero, of the distinct occupied exponents.
Indeed the transpose of the square matrix on as many rows as terms evaluates a polynomial of smaller degree at those exponents, and \(\alpha\ne0\).

For each of \(U_0,V_0\) separately, use [C147 v311, (3)](Yin_C_G0147_v311.md#gaps) at degree cutoff \(d\).
Cut at consecutive gaps greater than
\[
        T_1=\lceil C_1 d J_0^2\log^7(3dJ_0)\rceil .
\]
Each block has at least the order of its row at \(\alpha\).
Here \(C_1\) is the absolute constant in that estimate, with its [degree input from Voutier at statement scope](../audits/literature/Vou96/Yin_U001.md#height).
For an entire row \(L_0=\sum_i X^{a_i}L_i\) with block starting exponents \(a_i\), the \(L_i\) are ordinary of degree at most \(sT_1\).
If \(j\) is the order of this row then
\[
               \theta^j L_0(\alpha)
                          =\sum_i\alpha^{a_i}\theta^j L_i(\alpha).
\]
Every other term of the product rule contains a derivative of \(L_i\) of smaller order, which vanishes.
This yields an integral Laurent polynomial \(\sum_i X^{a_i}\theta^j L_i\).
It has support contained in the original support and length at most \(e^{J_0}(1+sT_1)^j\).

In (15) use these rows instead of the full derivatives and clear factorials to obtain \(B(\alpha)=m A(\alpha)\ne0\) as in (5).
The support box is unchanged.
For an absolute constant \(C_2\) take
\[
 J=C_2\big(1+J_0+s\log(2+sT_1)+s\log(2s)\big).
\]
This covers the two multipliers \(b!\) and \((b+a)!\).
We have
\[
  \log(2+J_0)\ll k^2,\quad
  \log(2+T_1)\ll D+k^2,\quad
  \log(2+J)\ll k^2+\log(2+D).
\]
Using (5) and (14) proves (2).
No field degree in (8)–(9) was taken from the coefficient field of the original rational function.
The descent to the integer rows precedes the use of (5).

<a id="application"></a>
## A congruence over all primes above one rational prime

For \(\log\log m\ge(\log d)^\delta\), the term \(C\log(2+\log d)\) in (2) is at most \((\log d)^\delta/2\) eventually.
It follows that \(C e^{4H}\ge\delta\log\log d-O(1)\), giving (3).

For (4) put \(R_P=dP-XP'\), \(F=(PE-D_0R_P)/p\), \(G=P D_0\).
These form an integral pair with zero finite contribution by the congruence and the leading coefficient of \(G\).
At every \(\gamma\in\Omega\), \(P'(\gamma) D_0(\gamma)\ne0\).
Also
\[
                    \frac F G=\frac{E}{pD_0}-\frac{R_P}{pP}.
\]
The right side has its coefficient of \(t^{-1}\) equal to \(1/p\) in the coordinate of (1), since \(X P'/P\) has coefficient one there and the first term is regular.
The [circle estimate of C992 v1](Yin_C_G0992_v1.md#circle) bounds \(I(R_P/(pP))\) by an absolute constant.
Indeed \(d\) is even by irreducible reciprocity at positive measure, and \(R_P/P=d/2-(X P'/P-d/2)\).
The centered summand divided by \(p\) has positive logarithmic integral at most \(\log(1+d/(2p))\), while \(d/(2p)<1\).
Thus the triangle inequality at each embedding gives \(H\le\mu+H_E+O(1)\), using \(m(D_0)=0\), and (3) proves the claim on \(H_E\).

This argument requires the full ideal \(p\mathcal O_K\) for the application.
In (2) it allows other poles without any restriction on their arithmetic nature.
For primes outside the stated range of (4), it does not supply the degree estimate of [C1028 v7](Yin_C_G1028_v7.md#statement) for coefficients in arbitrary number fields.
It also leaves open how to find corrections of small signed cost on shrinking inputs.

## Assessment history

### Decision integer-value-on-an-orbit

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:01 |
| status | proved |
| reason | I accept (2)–(4) and the uniform intermediate estimate (5) after R3316 and R3317. The small number of occupied scales comes from the common generators, including the boxes of the rational rows obtained by simultaneous descent. Separating leading coefficients before that descent preserves a nonzero pair even when the cancellation orders depend on the conjugate. Translating the derivative blocks keeps the estimates independent of the original Laurent spans. In (4) I use I for the integral of the positive logarithm against probability arclength as in the circle input. I retain the verification limits of the two Witt steps and the other external inputs recorded in v7. For moderate primes the estimate alone does not give a growing signed bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v8](#statement) | Bound for the logarithmic size of a common integer or reciprocal leading coefficient on a small orbit, allowing arbitrary fields, all orders and additional poles. |
| argument | [Integer ratios](#integer) | Uniform bound with a common small generating box. |
| argument | [Scales](#parameters) | Parameters forced by a failure of the size bound. |
| argument | [Auxiliary roots](#inputs) | Asymmetric inequality and height sums. |
| argument | [One row](#row) | Rounding and summation over individual fields. |
| argument | [Leading terms](#separation) | Common separation by the dimension of the generating box. |
| argument | [Two images](#ratio) | Fiber products and comparison at distinct images. |
| argument | [Rational descent](#descent) | Extracting nonzero leading rows over the rationals. |
| argument | [Derivatives](#blocks) | Translated blocks at a common order. |
| argument | [Large primes](#application) | Derivative congruence with coefficients over arbitrary number fields. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#excess) | Asymmetric estimate. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#sources) | Verification limits. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Projective pair height and local norms. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#subsum) | Width of a minimal relation. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#nd26-u001) | Asymmetric estimate. |
| dependency | [C901 v624](Yin_C_G0901_v624.md#excess) | Decomposition including complex distances. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Local weights. |
| dependency | [C944 v5](Yin_C_G0944_v5.md#discriminants) | Relative field estimate. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#witt) | Two steps used in the proof. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#chain) | Transcription of the needed steps. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#approximation) | Construction of the approximate equation. |
| dependency | [C944 v5](Yin_C_G0944_v5.md#minor) | Root height sum. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#gap) | Generator separation. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity over the rationals. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#fibers) | Degrees of products. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#box) | Joint support. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#descent) | Simultaneous rational rows. |
| dependency | [C147 v311](Yin_C_G0147_v311.md#gaps) | Derivative cuts. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Lower bound at statement level. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#circle) | Centered logarithmic derivative. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#statement) | Integral case for all primes above the degree. |
| support | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | Scope of reported checks. |
| review | [R3316](../audits/reviews/Yin_R_G3316_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3317](../audits/reviews/Yin_R_G3317_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-integer-value-on-an-orbit)
