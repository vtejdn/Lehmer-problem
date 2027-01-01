---
author: Yin
---

# Products from two inverse images near a rational ratio of exponents

<a id="origin"></a>
## Keeping the error in the ratio

On 1 January 2027 UTC I developed this argument for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The family in [S90](../strategies/Yin_S_G0090.md#mechanism) also led to a [test at irrational limiting ratios](Yin_C_G1024_v3.md#statement).
I give a separate proof here without using the result of that test.
When the two powers are nearly in a fixed rational proportion, a third power records the error exactly.
It has low height even at the upper endpoint, where there is a loss in the bound for the house.
Eliminating the remaining power then leaves a relation of bounded length.

<a id="statement"></a>
## Bounds around each rational ratio

For integers \(b\ge3,\ 1\le a<b,\ r\ge1\) set
\[
  B(X)=X^b-X^a-1,\qquad B^*(X)=1-X^{b-a}-X^b,\qquad
  G(X)=X^{b+1}B(X)/B^*(X),\qquad N=r(2b+1)-2.
\]
Use any nonzero algebraic numbers \(x,y,u\) satisfying
\[
      B^*(x)B^*(y)\ne0,\qquad G(x)=G(y)=u,\qquad xy=u^r .           \tag{1}
\]
Coincident points are allowed.
Write \(h\) for the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) with local degrees and
\(m(P_u)=[\mathbb Q(u):\mathbb Q]h(u)\) for the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) of the primitive integer minimal polynomial with positive leading coefficient, including that coefficient.
Use natural logarithms and count every complex embedding.

For each rational \(\rho\in[0,1]\) there are an open interval \(I\) containing \(\rho\) and a constant \(c>0\) such that whenever \(a/b\in I\) and \(u\) is nontorsion in (1),
\[
 \boxed{\quad Nh(u)\ge c,\qquad
   m(P_u)\ge\frac{c}{1+\log(b/(b-a))} .\quad}                       \tag{2}
\]
In particular for \(\rho<1\) there is a positive constant lower bound for the total measure throughout some neighborhood.
Only the passage to total measure uses the [house theorem of Dimitrov](../audits/literature/Smy08/Yin_U001.md#smy08-house) at its recorded statement scope.

<a id="size"></a>
## Size at the two endpoints

Inversion of all three elements preserves (1) by the reversal formula for \(B^*\) and the nonzero values.
All three elements are units.
Indeed at any finite place arrange by inversion that \(|u|\ge1\) and let \(L=\max(|x|,|y|)\ge |u|^{r/2}\).
If \(L>1\), dominance of the leading terms at the larger argument would give \(|u|=L^{b+1}> L^{2/r}\).
Consequently \(L=1\) and the product condition gives the assertion.

At any complex embedding arrange the same inequalities by inversion and put
\[
      \delta=(b-a)/b,\qquad \lambda=b\log L,\qquad E=1+\log(1/\delta).
\]
Since the smaller modulus is at least \(1/L\) and the denominator at the larger argument has modulus at most \(3L^b\),
\[
  L^{b+1}(1-e^{-\delta\lambda}-e^{-\lambda})\le3|u|\le3L^{2/r}.
\]
For \(\lambda\ge1\) this gives
\[
 \delta/2\le1-e^{-\delta\lambda}
       \le e^{-\lambda}+3e^{-(1-1/b)\lambda}
       \le4e^{-2\lambda/3}.
\]
Thus for some absolute \(C\), also when \(\lambda<1\), before or after inversion,
\[
   b|\log|x||,\quad b|\log|y||,\quad N|\log|u||\le C E .            \tag{3}
\]
Here \(N\le3br\) and \(|\log|u||\le2\log L/r\).

<a id="relations"></a>
## Fixed equations in small entries

We will repeatedly apply the following consequence of [C904 v271, (2)](Yin_C_G0904_v271.md#statement) over \(\mathbb Q\).
Suppose a fixed Laurent polynomial with rational coefficients vanishes on a sequence of tuples of nonzero algebraic numbers with each height tending to zero.
Partition its nonzero terms into minimal vanishing subsums at each sample and take a subsequence with the partition fixed.
Every quotient of the monomials in the same part is torsion eventually.
Indeed those quotient heights tend to zero by the height inequalities for products and powers, hence fall below \(1/(16s^2)\) for a part of length \(s\).
The degrees of the quotients are therefore bounded by that result.
At bounded degree and bounded height there are only finitely many minimal polynomials, by expanding the root product and bounding every coefficient by the exponential of the total measure times a binomial coefficient.
It follows that such quotients eventually have height zero, hence are torsion by the [zero measure characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
This conclusion also applies to a fixed list of terms before collection, for instance when two different variables take identical values.

Here is a precise way of using these relations.
Label the entries of the tuple \(s_1,\ldots,s_t\), understood as sequences along the remaining subsequence after dropping an initial segment.
Let \(D\) be the rational span in \(\mathbb Q^t\) of all integer vectors \(\nu\) for which \(s^\nu\) is torsion at every sample.
An integer vector in \(D\) also has this property, by clearing denominators and taking a power.
Choose a basis of \(\mathbb Q^t/D\), and let \(v_i\) be the coordinates of the class of the \(i\)-th standard vector, all multiplied by one common positive integer \(m\) to make them integral.
For any single sample \(s^0\) from this subsequence make the replacements
\[
                 s_i\longmapsto s_i^0 z^{v_i}                        \tag{4}
\]
in independent variables \(z_j\), one per basis vector.
Within each part all monomials acquire the same power of \(z\), so the equation now holds identically.
This is also true if the polynomial is already zero.
In particular, independent classes can be put first in the basis and their entries acquire distinct independent \(m\)-th powers.

For elimination we use the following elementary version of the [resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
For two polynomials \(P,Q\) of degree \(e\) over a field take the determinant of
\[
       (A,B)\longmapsto AP+BQ,\qquad
       \deg A,\deg B<e,\qquad \deg(AP+BQ)<2e
\]
in the monomial bases.
This is polynomial in the coefficients.
It vanishes exactly for a common nonconstant factor.
Indeed such a factor gives a kernel vector by dividing \(Q,-P\) by it, whereas coprimality forces \(P\mid B\) by [Bézout over the polynomial ring](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals), hence \(B=A=0\).
A common root gives a singular map by evaluation.

<a id="bounded"></a>
## Excluding bounded degrees of the defining trinomial

Suppose the first inequality in (2) fails to hold with any positive constant on any neighborhood.
Take a sequence of nontorsion products for which \(a/b\to\rho\) and \(Nh(u)\to0\).
In particular \(br h(u)\to0\) since \(N\ge br\).

If \(b\) stays bounded along a subsequence fix \(a,b\) there.
For indeterminates \(t,v\) put \(L_t(X)=X^{b+1}B(X)-t B^*(X)\).
Take the preceding determinant of \(L_t(X)\) and \(X^{2b+1}L_t(v/X)\).
It gives a fixed integer polynomial \(J(t,v)\) vanishing at \((u,u^r)\), including when \(x=y\).
For each integer \(r\ge1\) we have \(J(t,t^r)\not\equiv0\).
Indeed as \(t\to+\infty\), every complex root of \(L_t\) is \(O_b(t^{1/(b+1)})\), since for large \(|X|\) we have \(|B(X)|\ge|X|^b/2\) and \(|B^*(X)|\le3|X|^b\).
No two roots can then have product \(t^r\).
Both polynomials keep degree \(2b+1\), with nonzero constant terms for these \(t\).
Their [complex factorizations](../audits/literature/Sha23/readme.md#polynomials) show that the determinant is nonzero there.
For bounded \(r\) there are thus only finitely many possible products, contradicting nontorsion and \(Nh(u)\to0\).
For \(r\to\infty\) distinct monomials of \(J\) give distinct powers of \(u\) eventually, whereas \(u,u^r\) have heights tending to zero.
The preceding subsum argument would force a nonzero power of \(u\) to be torsion.
This excludes the bounded subsequence, so \(b\to\infty\).

<a id="weights"></a>
## The main powers have positive height

Use
\[
  Z=x^b,\quad W=x^a,\quad T=u^{br},\quad S=u^{ar},
  \qquad U=u/x,\quad V=u/y.
\]
Write \(Z'=y^b=T/Z,\ W'=y^a=S/W\).
The entries \(T,S,U,V\) have heights tending to zero since \(brh(u)\to0\), (3) bounds \(h(x),h(y)\) by \(CE/b\), and \(E\le1+\log b\).
Dividing \(xZ(Z-W-1)=u(1-Z/W-Z)\) by \(xZ\) and doing the same for \(y\) gives
\[
     F_U(Z,W)=F_V(Z',W')=0,\qquad
     F_U(Z,W)=Z-U/Z-W+U/W+U-1 .                                    \tag{5}
\]
If \(h(Z)\to0\) along a subsequence, all four main powers there have heights tending to zero by the product identities and \(h(W)=a h(Z)/b\).
Apply the subsum argument to both equations (5).
Take an embedding where \(|u|\ne1\), which exists for a nontorsion unit, and divide logarithmic moduli there by \(\log|u|\) to give additive weights.
Torsion has weight zero, so every term in each equation must share a weight with at least one other term.
Exchange \(x,y\) for this argument if necessary and let the weight \(s\) of \(x\) be at least \(r/2\).
Then \(bs\) in the first equation is strictly larger than all the other weights
\[
        1-(b+1)s,\quad as,\quad 1-(a+1)s,\quad 1-s,\quad 0 .
\]
This is impossible.
Consequently \(b h(x)\) is bounded away from zero on a tail, as is \(b h(y)\) since \(h(T)\to0\).
In particular \(h(u)/h(x)\to0\).

<a id="coordinates"></a>
## The power recording the error

Write \(\rho=p/q\) in lowest terms, \(0\le p\le q\), \(q>0\), and choose fixed integers \(k,l\) with \(kq+lp=1\).
At both endpoints use \(k=1,\ l=0\).
Put
\[
 n=qa-pb,\qquad R=x^n,\qquad R'=y^n,\qquad
 w=Z^k W^l,\quad w'=(Z')^k(W')^l,\quad H=T^k S^l.
\]
Then
\[
 \begin{split}
 &Z=w^q R^{-l},\quad W=w^p R^k,\qquad
 Z'=(w')^q(R')^{-l},\quad W'=(w')^p(R')^k,\\
 &ww'=H,\qquad H^q=T(RR')^l,\qquad RR'=u^{nr},\qquad UV=u^{2-r}.
 \end{split}                                                        \tag{6}
\]
These equalities follow by adding the exponents and using \(kq+lp=1\).
Both \(R,R'\) have heights tending to zero.
For \(\rho<1\) use \(n=o(b)\) and \(E=O(1)\) in (3).
At \(\rho=1\) use \(|n|=b-a\) and \(\delta(1+\log(1/\delta))\to0\).
Thus the five entries \(U,R,V,R',H\) all have heights tending to zero.

After passing to a subsequence either \(n\ne0\) always or \(n=0\) always.
In the first case \(U,R\) have independent classes in the construction of (4), even after any further subsequence.
Indeed a fixed relation \(U^i R^j=u^i x^{nj-i}\) torsion at every sample would imply
\[
             |nj-i|h(x)=|i|h(u).
\]
Since \(h(u)/h(x)\to0\), the integer \(nj-i\) is eventually zero.
Then \(u^i\) is torsion, so \(i=0\) and \(j=0\).
In the second case \(R=R'=1\), \(0<p<q\), and the class of \(U\) is still nonzero by the same height comparison.
For \(n\ne0\) each of \(R,R'\) is nontorsion on a tail since \(h(x),h(y)>0\).

<a id="elimination"></a>
## Removing the common roots before elimination

Consider the polynomial in \(t\)
\[
 \begin{split}
    P_{U,R}(t)&=t^q F_U(t^q R^{-l},t^p R^k)=A(t)+U B_0(t),\\
    A(t)&=t^q(t^q R^{-l}-t^p R^k-1),\\
    B_0(t)&=t^q+t^{q-p}R^{-k}-R^l.
 \end{split}                                                        \tag{7}
\]
It vanishes at \(w\).
The construction with \(V,R'\) vanishes at \(w'\).
If \(n\ne0\) leave (7) unchanged and put \(D_0=1\).
If \(n=0\), let \(D_0\) be the fixed monic gcd of \(A,B_0\) in \(\mathbb Q[t]\), now with \(R=1\).
Every common root is nonzero and satisfies
\[
      t^q-t^p=1,\qquad t^{p+q}=-1
\]
by dividing \(B_0(t)\) by \(t^q\) and substituting the first equality.
Thus these are roots of unity and \(D_0(0)=\pm1\), since this constant is rational of modulus one.
Neither \(w\) nor \(w'\) is torsion in this case, by (6) and the lower bounds for \(h(Z),h(Z')\).
We may divide both equations by \(D_0\).

Write \(\widetilde P_{U,R}=P_{U,R}/D_0\) and similarly for the other pair.
The degrees are both \(e=2q-\deg D_0\) with nonzero constant terms.
Indeed if \(p<q\) the leading and constant coefficients before division are \(R^{-l},-U R^l\).
For \(p=q=1\) we have \(n\ne0\) and (7) is
\[
             (1-R)t^2+(U-1)t+U(R^{-1}-1).                            \tag{8}
\]
Here \(R,R'\ne1\).

Take the determinant described above for
\[
              \widetilde P_{U,R}(t),\qquad
              t^e\widetilde P_{V,R'}(H/t).                           \tag{9}
\]
It vanishes by \(w w'=H\).
This is a fixed Laurent polynomial equation over \(\mathbb Q\) in the five small entries, setting \(R=R'=1\) from the outset if \(n=0\).
Apply (4), putting \(U\) first in the basis and \(R\) second if \(n\ne0\).
Use the same letters for the resulting monomials.
Thus \(U=U^0 z_1^m\) and either \(R=R^0 z_2^m\) or \(R=1\).
The determinant vanishes identically.
The degrees and nonzero constant terms persist over the rational function field since they hold at the chosen sample \(z_j=1\).

<a id="irreducibility"></a>
## Irreducibility with one free parameter

Let \(K\) be an algebraic closure of the field of rational functions over \(\mathbb C\) in all the \(z_j\) other than \(z_1\).
We show that \(\widetilde P_{U,R}\) is irreducible in \(K(z_1)[t]\).
First \(A/D_0,B_0/D_0\) are coprime in \(K[t]\) and the former has a simple zero.

* For \(n\ne0,\ p<q\), \(R\) is transcendental over \(\mathbb C\) and \(B_0(0)\ne0\).
  At a common nonzero root put \(z=t^q R^{-l},\ v=t^p R^k\).
  We would have \(z-v=1\) and \(1-1/z+1/v=0\), hence \(zv=-1\).
  Both \(z,v\) would be complex constants, whereas \(v^q/z^p=R\).
  The factor \(t^q R^{-l}-t^p R^k-1\) has degree \(q\) and nonzero constant term, also for \(p=0\) when the constant is \(-R-1\).
  A repeated root would satisfy \(z-v=1\) and \(qz=pv\) by differentiation, again forcing constants since \(q\ne p\).
  Thus it supplies a simple zero.
* For \(p=q=1\), \(A=t((1-R)t-1)\) has a simple zero at zero.
  The other polynomial \(B_0=t+R^{-1}-1\) does not vanish there, and a common nonzero root would imply \(R^2-R+1=0\), impossible.
* For \(n=0\) coprimality after division holds over \(\mathbb Q\) by definition, hence over \(K\) by Bézout.
  The real polynomial \(t^q-t^p-1\) has a real root \(>1\), by its signs at one and at infinity.
  Its derivative is positive on \((1,\infty)\).
  That root is simple in \(A\) and was not divided out.

For clarity, as a polynomial in \(z_1\) over \(K[t]\) the first member of (9) is
\[
             A/D_0+z_1^m U^0 B_0/D_0 .
\]
No factor of positive degree in \(t\) alone can divide both coefficients.
In a product of two factors of positive \(z_1\)-degree, reduce modulo \(t-t_0\) at the simple zero just found.
The leading coefficient remains nonzero, so both degrees are preserved and each factor reduces to a monomial of positive degree.
Both constant terms in \(z_1\) would therefore vanish at \(t_0\), contradicting simplicity.
Hence the polynomial is irreducible in \(K[t,z_1]\).
Since it has positive degree in \(t\), it is primitive over \(K[z_1]\).
The [primitive product lemma](../audits/literature/Hun74/readme.md#primitive-products) applies to that polynomial ring in one variable over a field.
Indeed this is a unique factorization domain by degree induction and Bézout for irreducibles.
Clearing denominators in a putative factorization over \(K(z_1)\) and dividing out both contents would then give a polynomial factorization up to a nonzero constant.
This proves the asserted irreducibility.

<a id="products"></a>
## Comparing products of roots

The polynomials (9) over \(K(z_1)\) have a common factor and the same degree, so they are proportional by irreducibility of the first.
For a polynomial \(P\) of degree \(e\) with nonzero constant term let \(\pi(P)\) be \((-1)^e\) times the constant term divided by the leading coefficient.
Reversal with \(H/t\) changes this ratio into \(H^e/\pi(P)\).
Consequently
\[
          \pi(\widetilde P_{U,R})\pi(\widetilde P_{V,R'})=H^e .       \tag{10}
\]
This identity of rational functions holds back at the chosen sample, since the nonzero leading coefficients there allow evaluation at \(z_j=1\).
The original relations (6) at that sample now give contradictions in all three cases.

* If \(n\ne0,\ p<q\), the left side in (10) is \(UV(RR')^{2l}\), while \(H^{2q}=T^2(RR')^{2l}\).
  Thus \(u^{2br}=u^{2-r}\), or \(u^N=1\).
* If \(p=q=1\), (8) gives \(T^2=H^2=UV/(RR')\).
  Then \(u^{(a+b+1)r-2}=1\).
* If \(n=0\), division by \(D_0\) changes each ratio by the same sign.
  We get \(UV=H^e\) with \(H=u^{br/q}\).
  Here \(q\mid b\) and \(e\ge q+1\) since \(B_0\) has degree \(q\) and the factor of \(A\) away from zero has at least one root surviving division.
  In particular \(e br/q+r-2>0\).

In every case nontorsion fails.
This proves the first inequality in (2) with a positive constant on some neighborhood.

<a id="total"></a>
## What the estimate gives for total measure

A nontorsion unit has degree \(d>1\).
For its monic irreducible noncyclotomic polynomial I use [Dimitrov, Theorem 1 on p. 1 of arXiv:1912.12545v1](../literature/pdf/Dim19.pdf#page=1) at the [checked statement and edition scope](../audits/literature/Smy08/Yin_U001.md#smy08-house), without rechecking the proof.
By (3),
\[
        \frac{\log 2}{4d}\le\log\max_\sigma|\sigma u|
                   \le\frac{CE}{N}.
\]
Thus \(d h(u)\ge(\log 2)Nh(u)/(4CE)\).
Reducing the constant in (2) gives both assertions.
Below the upper endpoint one may shrink the interval so that \(E\) is bounded.

For example, the solution \(x=y=u=1\) has measure zero and shows why nontorsion is required.
The error power \(R\) is identically one for exact proportionality, while \(a=b-1\) gives \(R=x^{-1}\) and \(E=1+\log b\).
In the latter range the height lower bound is uniform but the degree estimate can lose a logarithm.
This argument gives no positive uniform total bound at the upper endpoint and no reduction of general integer polynomials to (1).

## Assessment history

### Decision rational-ratio-bounds

| Field | Value |
| --- | --- |
| date | 2027-01-01T09:49 |
| status | proved |
| reason | I accept (2) after R3256 and R3257. The fixed equations in the low height coordinates pass to Laurent identities with all constants evaluated at the same sample. Exact proportionality requires removal of the common torsion divisor. The root products are taken only after this removal and with the changed constant term at the upper endpoint. The determinant argument includes coincident sheets. The attribution raised in R3256 is supplied by the existing check of Hungerford, Theorem III.6.15, applied over the polynomial ring in t at the linear factor of a simple zero. The proof here establishes that case directly. Only the degree estimate used here loses the logarithm at the upper endpoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1024 v4](#statement) | Uniform scaled height near each rational ratio, including zero and one, and passage to total measure with the displayed factor. |
| argument | [Local estimates](#size) | Simultaneous inversion, units and the degree dependent logarithm. |
| argument | [Fixed equation](#relations) | Minimal subsums, formal monomial substitution using all pointwise torsion relations and the determinant criterion. |
| argument | [Bounded degree of the trinomial](#bounded) | Exclusion by a fixed polynomial in two arguments. |
| argument | [Main powers](#weights) | Lower height by a unique extremal weight in one of the equations. |
| argument | [Exact error](#coordinates) | Choice of the power of small height and independence of the selected coordinates. |
| argument | [Common roots](#elimination) | Removal of the torsion divisor and the determinant with the actual degrees. |
| argument | [Simple zero](#irreducibility) | Reduction at the indicated linear prime and passage to the fraction field. |
| argument | [Root products](#products) | Contradiction after specialization in each branch. |
| argument | [Total measure](#total) | Use of the house bound and the upper endpoint qualification. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute logarithmic height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and the zero case. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | Dimitrov at the recorded statement scope. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#statement) | Degree bounds for minimal subsums. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant convention. |
| dependency | [../audits/literature/Hun74/Yin_U007.md](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial Bézout identity. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#polynomials) | Complex polynomial factorization. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Gauss lemma over a unique factorization domain. |
| support | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#eisenstein) | Attribution of the direct reduction argument to Theorem III.6.15 on printed pages 164 and 165. |
| review | [R3256](../audits/reviews/Yin_R_G3256_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3257](../audits/reviews/Yin_R_G3257_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-ratio-bounds)
