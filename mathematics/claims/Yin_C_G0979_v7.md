---
author: Yin
---

# An early difference of cyclotomic products and a late change under negation

<a id="origin"></a>
## The third polynomial in a pencil

On 30 December 2026 UTC I developed this argument as a research delegate for Sheng Yin in [the search for a third line](../strategies/Yin_S_G0068.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether an early difference between two products of cofactors forces an early contribution from the original polynomial in a comparison of the two lines.
The [cancellation of a finite initial segment in C917 v22](Yin_C_G0917_v22.md#euler) suggests prescribing the quotient of the lines to high order.
Here the prescribed quotient and its arithmetic mean with one are both quotients of cyclotomic products.
The construction preserves integrality of the third polynomial and coprimality of the first two.
Along shrinking records the third measure must grow if the binomial indices of the remaining cofactor quotient lie between the order of agreement and a fixed multiple of that order.

<a id="statement"></a>
## An arbitrary odd order of agreement and the measure of the arithmetic mean

Use natural logarithms and probability arclength \(\nu\) on the unit circle.
For a nonzero polynomial use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), with the convention of Den09, arXiv:0905.0604v1, Section 1, pp. 1–2.
Thus
\[
 m\left(a\prod_i(X-\alpha_i)\right)
     =\log|a|+\sum_i\log\max(1,|\alpha_i|),
\]
with multiplicities.
Write \(D_-(X)=D(-X)\) for any polynomial or rational function \(D\).
A cyclotomic product here has constant term one, with \(1-X\) at order one, and can include repetitions or be empty.
Use \(\operatorname{ord}_0 0=\infty\).

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Assume for a root \(\alpha\) that
\[
                 [\mathbb Q(\alpha^n):\mathbb Q]=d
                         \qquad(n\ge1).
\]
These hypotheses come from the [reduction to strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records).
A strict record attains the least positive measure among all nonzero integer polynomials through degree \(d\), strictly below the minimum through degree \(d-1\).
Every sequence of such records with \(\mu\to0^+\) has the stated properties eventually.

For coprime cyclotomic products \(Q_1,Q_2\in\mathbb Z[X]\), put
\[
 \begin{aligned}
 F&=P Q_1,\qquad G=P Q_2,\qquad A=F,\qquad B=G_-,\qquad C=(A+B)/2,\\
 R&=B/A,\qquad
 T=RR_-=\frac{Q_2 Q_{2,-}}{Q_1 Q_{1,-}},\qquad
 S=R/R_-=\frac{(FG)_-}{FG},\\
 J&=\operatorname{ord}_0(Q_1Q_{1,-}-Q_2Q_{2,-})
        =\operatorname{ord}_0(T-1),\qquad K=\operatorname{ord}_0(S-1).
 \end{aligned}                                                       \tag{1}
\]
Here \(Q_{i,-}(X)=Q_i(-X)\).
Require \(C\in\mathbb Z[X]\), equivalently \(Q_1\equiv Q_2\pmod 2\), since \(P_-\equiv P\) and the reduction of \(P\) is nonzero.
All three constant terms are one.
For positive integers \(j\) define
\[
 b_j=\frac{1-X^j}{1+X^j},\qquad
 W=b_2 b_4=\frac{(1-X^2)^2}{1+X^4},\qquad
 Y=\frac{1+W}{2}=\frac{1+X^6}{(1+X^2)(1+X^4)},\qquad V=T/W^2.
\]

For each odd integer \(N\ge\max(5,d)\) there exist distinct \(Q_1,Q_2\) as above, monic and reciprocal of the same even degree, such that \(A,B\) are coprime and
\[
 \begin{aligned}
 R&=W+2X^N+O(X^{N+1}),&
 C/A&=Y+X^N+O(X^{N+1}),\\
 T&=1-4X^2+O(X^4),&
 S&=1+4X^N+O(X^{N+1}).
 \end{aligned}                                                       \tag{2}
\]
Thus \(J=2\) and \(K=N\), with \(K/d\) arbitrarily large even for fixed \(P\).
The polynomials \(A,B,C\) are monic reciprocal of the same degree, and \(m(A)=m(B)=\mu\).
In this construction \(V\) has a finite expansion
\[
                     V=\prod_{j\ge1}(1-X^j)^{t_j},\qquad
                  t_j\in\mathbb Z,\qquad
                  \operatorname{supp}t\subset (N,34N].                \tag{3}
\]

More generally assume (1), the integrality of \(C\), and \(R=W+O(X^N)\) for an odd \(N\ge\max(5,d)\).
In the unique finite expansion of \(V\) by the binomials in (3) we have \(t_j=0\) for \(j\le N\).
The exponents may have either sign and their indices have no prescribed upper bound.
For an absolute constant \(c>0\) and every integer \(L\ge2\) we have
\[
 \sum_{N\le j\le LN}|t_j|
 \le (1+\log L)\exp\!\left(c(1+2\mu+m(C)+\log L)\log^3(2L)\right).   \tag{4}
\]
For \(x\) large put \(\Psi(x)=x^{1/10}/(\log x)^3\).
Uniformly as \(\mu\to0^+\) the full list satisfies
\[
              \sum_{j\ge N}j|t_j|\gg N\Psi(\log(1/(4\mu))).           \tag{5}
\]
Consequently for any fixed \(L\ge2\), along every such sequence with \(\mu\to0^+\) and \(\operatorname{supp}t\subset[N,LN]\),
\[
                                 m(C)\longrightarrow\infty .           \tag{6}
\]
In particular (6) applies to the construction in (2) with \(L=34\).
In that case \(C\) eventually has a nontorsion root and there is no common divisor to remove.
The estimates use no assumed upper bound on the degrees of the cofactors.

<a id="construction"></a>
## Clearing the signed factors with two coprime polynomials

All roots of \(P\) are nontorsion by irreducibility and positive measure.
Reciprocity pairs them with their inverses, with no fixed point, so \(d\) is even.
Two distinct roots cannot have a root of unity as their quotient.
Indeed if the quotient had order \(k\), two of the \(d\) embeddings of \(\mathbb Q(\alpha)\) would agree on \(\alpha^k\), contrary to the hypothesis on the degrees of powers.
In particular \(P\) and \(P_-\) are coprime.

Use the [formal Euler recursion](Yin_C_G0917_v22.md#euler) to write
\[
 P=\prod_{j\ge1}(1-X^j)^{a_j},\qquad
 \frac{P}{P_-}=\prod_{\substack{j\ge1\\j\ {\rm odd}}} b_j^{a_j}.
                                                                    \tag{7}
\]
At step \(j\) the negative of the coefficient at \(j\) after division by the earlier factors determines \(a_j\in\mathbb Z\).
The second identity follows by cancelling the even indices and substituting \(-X\) in each odd factor.
Each coefficient uses only finitely many indices.

For odd \(j\le N\) put \(c_j=a_j-\mathbf1_{j=N}\).
Set \(c_2=c_4=1\) and all remaining \(c_j=0\).
Use \(I=\{j:c_j\ne0\}\) and \(l_j=|c_j|\) for \(j\in I\).
Choose integers \(M_j\) with
\[
       M_j>N,\qquad 2j\mid M_j,\qquad v_2(M_j)=3.                    \tag{8}
\]
Here \(v_2\) is the exponent of two.
Writing \(j=2^a q\) with \(q\) odd gives \(0\le a\le2\) on \(I\).
The least odd multiple of \(8q\) greater than \(N\) satisfies (8) and is at most \(N+16q\le17N\).
We use this upper bound only to obtain (3).

Take
\[
 \begin{aligned}
 Q_1(X)&=\prod_{j\in I}(1+X^{M_j})^{l_j},\\
 Q_2(-X)&=\prod_{j\in I}\left((1-X^{M_j})^{l_j} b_j(X)^{c_j}\right).
 \end{aligned}                                                       \tag{9}
\]
For \(s_j=\operatorname{sgn}c_j\) the second product uses the \(l_j\)-th power of
\[
        D_j(X)=\frac{1-X^{M_j}}{1+s_j X^j}(1-s_j X^j).
\]
Since \(1+s_j X^j\) divides \(1-X^{2j}\), which divides \(1-X^{M_j}\), this is an integer polynomial of degree \(M_j\) with constant term one.
The leading coefficient of the quotient before multiplication is \(-1/s_j\), and the last factor has leading coefficient \(-s_j\).
Their product is one for either sign.
Under \(X\mapsto1/X\) the first binomial \(1-X^{M_j}\) picks up \(-X^{-M_j}\), and \(b_j^{s_j}\) picks up \(-1\).
Thus \(X^{M_j}D_j(1/X)=D_j(X)\).
Both products in (9) are monic reciprocal of the same even degree \(\sum_{j\in I}M_j l_j\).
Replacing \(X\) by \(-X\) preserves the leading sign and reciprocity in this degree.
Reduction of \((1+s_jX^j)D_j=(1-X^{M_j})(1-s_jX^j)\) modulo two and cancellation of \(1+X^j\) give \(D_j\equiv1+X^{M_j}\).
This proves the required parity condition.

Every root of \(D_j\) is an \(M_j\)-th root of unity since both the quotient and the last factor have this property.
Every root of \(1+X^{M_j}\) has order dividing \(2M_j\) and failing to divide \(M_j\), hence has order of 2-adic valuation four.
The orders of the roots of \(D_j\) have valuation at most three, a condition preserved by negation since \(M_j\) is even.
The [cyclotomic factorization of Bel17, pp. 3 and 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001) gives cyclotomic products with our normalization.
This separation of root sets holds across all indices and multiplicities, even when several \(M_j\) coincide.
In particular \(Q_1\) is coprime to both \(Q_2\) and \(Q_{2,-}\).
Both cofactors have positive degree since \(2,4\in I\), so they are distinct.
The nontorsion roots of \(P,P_-\) avoid the cofactor roots and the two lists are disjoint.
It follows that \(A,B\) are coprime.
Since \(d\) is even, \(P_-\) is monic reciprocal of the same degree as \(P\).
Thus \(A,B\) and their arithmetic mean \(C\) are monic reciprocal of equal degree.
Any common root of \(C\) with either entry would be a common root of \(A,B\) by the relation.
Additivity and invariance under negation give \(m(A)=m(B)=\mu\).

<a id="orders"></a>
## The first coefficients and changes of argument

With the choices in (8) define
\[
 U_N=\frac{P_-}{P}
       \prod_{\substack{1\le j\le N\\j\ {\rm odd}}} b_j^{a_j-\mathbf1_{j=N}},
 \qquad
 E=\prod_{j\in I} b_{M_j}^{l_j}.
\]
The finite expression for \(U_N\) gives a rational function.
By (7) its formal expansion is
\[
       U_N=b_N^{-1}
           \prod_{\substack{j>N\\j\ {\rm odd}}} b_j^{-a_j}
             =1+2X^N+O(X^{N+1}).
\]
We have \(U_{N,-}=1/U_N\) since \(b_j(-X)=1/b_j(X)\) for odd \(j\).
Here \(U_{N,-}(X)=U_N(-X)\).
Both \(W\) and \(E\) are even, and \(E=1+O(X^{N+1})\).
Substitution of (9) gives
\[
             R=W U_N E,\qquad T=W^2 E^2,\qquad
             S=U_N^2,\qquad V=E^2.                                  \tag{10}
\]
This gives (2) since \(C/A=(1+R)/2\) and \(W=1-2X^2+O(X^6)\).
In particular the coefficient at order two in \(Q_1Q_{1,-}-Q_2Q_{2,-}\) is \(4\).
The first discrepancy of the normalized third entry from \(Y\) has coefficient one.
Using \(b_m=(1-X^m)^2/(1-X^{2m})\) in (10) gives
\[
      t_j=4\sum_{i\in I:\,M_i=j}l_i
                     -2\sum_{i\in I:\,2M_i=j}l_i .
\]
In this construction \(M_i\) and \(2M_k\) have different 2-adic valuations for every \(i,k\in I\).
Repeated \(M_i\) contribute with the same sign at each of their two indices.
The inequalities \(N<M_i\le17N\) give (3).

For any \(w\in\mathbb C^\times\), through degree four the product \(R(X)R(wX)\) equals
\[
            1-2(1+w^2)X^2+4w^2X^4+O(X^5).
\]
Its first difference from one is at two if \(w^2\ne-1\) and at four otherwise.
These coefficients agree with those of \(W(X)W(wX)\).
The difference \(R(X)-R(wX)\) has order two for \(w^2\ne1\), vanishes identically for \(w=1\), and has first term \(4X^N\) for \(w=-1\).
In particular the coefficients at indices \(1,\ldots,N-1\) of the normalized row \((1,R,C/A)\) are prescribed independently of \(P\).
The choice of cofactors uses the actual integral Euler exponents of \(P\).

<a id="degree"></a>
## The degree required by the change under negation

Now take any of the cofactors in the general assertion after (3).
The assumptions here allow \(A,B\) to share cyclotomic factors.
Every nontorsion root of \(P\) remains a pole of \(R\), since neither \(P_-\) nor any cyclotomic cofactor vanishes there.
Thus \(R\ne W\).
Since \(W\) is even and \(R=W+O(X^N)\), we have \(S=1+O(X^N)\) and \(V=1+O(X^N)\).
The quotient \(V\) is even, so \(V=1+O(X^{N+1})\) for odd \(N\).
Both its numerator and denominator after cancellation are cyclotomic products when scaled to constant term one.
Indeed a factor over \(\mathbb Q\) retains full cyclotomic factors by irreducibility, and negation preserves the set of roots of unity.
The [binomial expansion of C147 v130](Yin_C_G0147_v130.md#coordinates) therefore gives a finite list \(t_j\), with the overall sign fixed by \(V(0)=1\).
The recursion in (7) gives uniqueness and \(t_j=0\) for \(j\le N\).
This also covers the empty list when \(V=1\).

Write \(\deg_\Sigma\) for the sum of the numerator and denominator degrees of a nonzero rational function after common division.
For \(H=Q_{2,-}/Q_1\) let \(H_1/H_0\) be its reduced pair with constants one.
In \(T=H H_-\) the numerator \(H_1 H_{1,-}\) and denominator \(H_0 H_{0,-}\) are coprime.
Within each pair this follows from reduction.
Across the pairs, \(H_1\) and \(H_{0,-}\) divide \(Q_{2,-}\) and \(Q_{1,-}\), respectively, while \(H_{1,-}\) and \(H_0\) divide \(Q_2\) and \(Q_1\).
The assumed coprimality of \(Q_1,Q_2\) excludes any intersection in either case, independently of repeated roots.
Thus \(\deg_\Sigma T=2\deg_\Sigma H\).
From \(S=(P_-/P)^2 H/H_-\) and \(T=W^2 V\) we obtain
\[
  \deg_\Sigma S\le4d+\deg_\Sigma T
       \le 4d+16+\sum_{j\ge N}j|t_j|.                                \tag{11}
\]
Here \(W\) has numerator and denominator degrees four, and each binomial contributes its degree times the absolute exponent before possible cancellations.

Apply [C979 v5, (1)](Yin_C_G0979_v5.md#statement) to the integral polynomial \(Z=FG=P^2Q_1Q_2\) with denominator one at the primitive rotation of order two.
The nontorsion bases in the factors \(1-\gamma X\) of \(Z\) are the inverses of the roots of \(P\), each with multiplicity two.
Their stabilizer under multiplication by roots of unity is trivial by the hypothesis on the degrees of powers.
In particular negation changes these multiplicities, so \(K<\infty\).
The first odd index of \(Z\) with nonzero coefficient is \(K\), since \(S-1=(Z_- - Z)/Z\) and \(Z(0)=1\).
The reduced pair in C979 represents \(1/S\) and its degree sum \(D_2\) equals \(\deg_\Sigma S\).
Both \(P^2\) and \(P_-^2\) survive on their respective sides because their roots are disjoint and nontorsion.
All other factors have measure zero.
There is just one primitive rotation at this order, giving exactly \(M_2=4\mu>0\) in the notation of C979.
As \(\mu\to0^+\), its uniform conclusion gives
\[
             N\Psi(\log(1/(4\mu)))\le K\Psi(\log(1/(4\mu)))
                         \ll D_2.
\]
Use \(d\le N\) and \(\Psi(\log(1/(4\mu)))\to\infty\) to absorb \(4d+16\) in (11).
This proves (5).

<a id="comparison"></a>
## The cost of comparing the two rows

For a row \(x\) of nonzero polynomials or rational functions write
\[
 h_s(x)=\int\log\max_j |x_j(e^{-s}\xi)|\,d\nu(\xi),\qquad
 m_s(D)=h_s((D)),\qquad s>0.
\]
The centered [Jensen formula of Hay59, Part I, Section 1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives \(m_s(D)\ge0\) for a polynomial with constant term one.
This includes the case of zeros on the circle of integration.
All the logarithms below are integrable since the functions are rational and nonzero.

Take \(x=(A,B,C)\) and \(y=(1,W,Y)\).
Apply [C972 v2, (1)](Yin_C_G0972_v2.md#statement) over \(\mathbb Q\) with scalars \((a,b,c_0)=(1,-1,2)\) in \(aA=bB+c_0 C\).
The two rows satisfy the same relation and all entries have constant term one, so its order parameter is \(r=0\).
The expressions for \(W,Y\) give integral Taylor series since their denominators have constant term one.
Their zeros and poles lie on the unit circle, so the two functions are holomorphic and zero-free in the open disk.
The comparison order in C972 is
\[
          q=\operatorname{ord}_0(AW-B)
             =\operatorname{ord}_0(R-W)\in[N,\infty).
\]
In particular \(q>2r\).
Here \(q\) measures agreement with \(W\), while \(J=2\) in (1) follows from \(T=W^2+O(X^N)\).
In (2) the leading coefficients of \(AW-B,AY-C,BY-CW\) at \(q=N\) are \(-2,-1,1\), respectively.
The sum of measures charged by C972 is \(2\mu+m(C)\) since \(Q_1,Q_2\) are cyclotomic products.
Using \(h_s(y)\ge0\) from its first entry, for all \(s>0\) we find
\[
 h_s(A,B)\le h_s(x)
       \ll 1+2\mu+m(C)+\log^+(1/(Ns)).                              \tag{12}
\]
Here \(\log^+x=\max(0,\log x)\) for \(x>0\).
In particular small measure of the first two entries alone leaves the term \(m(C)\) on the right of (12) uncontrolled.

Let \(V=V_1/V_0\) be reduced with both constants one.
Set \(W_1=(1-X^2)^2\) and \(W_0=1+X^4\).
The pair
\[
                  (B B_- W_0^2,\ A A_- W_1^2)
\]
represents \(V\).
Its common divisor normalized at zero has nonnegative radial mean by Jensen, so cancellation can only decrease the radial log maximum.
On each circle the maximum of the two products is at most
\(\max(|A|,|B|)\max(|A_-|,|B_-|)\max(|W_0|,|W_1|)^2\).
The last maximum before squaring is at most four.
Integration and invariance under negation yield
\[
               h_s(V_1,V_0)\le2 h_s(A,B)+2\log 4.                   \tag{13}
\]

<a id="window"></a>
## Signed exponents in a fixed interval

Fix an integer \(L\ge2\).
If \(V=1\) or its first difference from one is beyond \(LN\), the left side of (4) vanishes by the recursion.
Otherwise let
\[
 b=\operatorname{ord}_0(V_1-V_0)=\operatorname{ord}_0(V-1),
 \qquad N<b\le LN,\qquad
 \ell_n=[X^n]\log V,
\]
where the formal logarithm has constant zero.
For every integer \(p\ge2\), (12) and (13) give
\[
 h_{1/(pb)}(V_1,V_0)
     \ll 1+2\mu+m(C)+\log(pL),
\]
and hence \(h_{1/(pb)}(V_1,V_0)\le A_*\log(2p)\) with
\(A_*=c_1(1+2\mu+m(C)+\log L)\ge1\) for an absolute \(c_1\).
We use [C972 v1, (1)](Yin_C_G0972_v1.md#statement) with the constant sequence of pairs \((V_1,V_0)\) over \(\mathbb Q\).
Both polynomials have integer coefficients, constant one and measure zero.
The measure sum is identically zero, so it tends to zero.
The bound with this fixed \(A_*\) holds at every required radius, and the theorem permits constant \(b\).
For this sequence the eventual conclusion at the chosen \(L\) applies to the pair itself and gives
\[
         \sum_{n\le LN}|\ell_n|
              \le \sum_{n\le Lb}|\ell_n|
              \le \exp\!\left(c_2 A_*\log^3(2L)\right)               \tag{14}
\]
with absolute \(c_2\).
The use of a constant sequence for each pair avoids any requirement of uniform onset as the pair or \(A_*\) varies.

Taking logarithms of the binomials and using [the divisor inversion in C147 v130, (2)](Yin_C_G0147_v130.md#coordinates) gives
\[
       \ell_n=-\sum_{k\mid n}\frac{t_{n/k}}{k},\qquad
       t_j=-\sum_{k\mid j}\frac{\mu_{\rm M}(k)}{k}\ell_{j/k},
\]
where \(\mu_{\rm M}\) denotes the Möbius function.
Indeed substitution gives the divisor sum of \(\mu_{\rm M}\), which vanishes except at one.
For \(j\le LN\) a term with \(\ell_{j/k}\ne0\) requires \(j/k\ge b>N\) and thus \(k\le L\).
For each \(k\) the surviving indices \(j/k\) are distinct as \(j\) varies.
The triangle inequality and \(\sum_{k\le L}1/k\le1+\log L\) now prove (4) from (14).

If all nonzero exponents lie in \([N,LN]\), (5) gives
\[
       \Psi(\log(1/(4\mu)))\ll L\sum_{N\le j\le LN}|t_j|.
\]
For fixed \(L\) a subsequence with \(m(C)\) bounded would contradict (4).
This proves (6).
A polynomial of constant term one whose roots are all roots of unity has measure zero by the root formula, so \(C\) has a nontorsion root eventually.
This proof allows cancellations among all the signed exponents and uses the window only in this last step.

<a id="separation"></a>
## The comparison obtained by removing the record

Consider more generally \(F=P Q_1,\ G=P Q_2\) with arbitrary integral cofactors of constant term one.
Let \(u,z\ne1\) be roots of unity, put \(B=G(zX)\), \(A=F\), and assume \(C=(A-uB)/(1-u)\) has algebraic integer coefficients.
For \(R=B/A\) let \(R^\#(X)=\overline R(zX)\), where the bar conjugates coefficients.
This is an involution since \(\bar z z=1\).
Then
\[
       T=RR^\#=\frac{Q_2(X)Q_2(zX)}{Q_1(X)Q_1(zX)},\qquad
       S=R/R^\#=\frac{(FG)(zX)}{(FG)(X)}.
\]
At \(z=-1\) these specialize to the quotients in (1).
If the first term of \(R-1\) is \(aX^h\), the coefficients at \(h\) in \(T-1,S-1\) are \(a+z^h\bar a\) and \(a-z^h\bar a\).
At least one is nonzero.
Thus \(\operatorname{ord}_0(R-1)\) is the minimum of the two orders, also when \(R=1\).

The comparison with the cofactors alone gives the identity
\[
 C_0=\frac{Q_1-uQ_2(zX)}{1-u},\qquad
 C-P C_0=\frac{u}{1-u}(P(X)-P(zX))Q_2(zX).                           \tag{15}
\]
If \(z\) has order \(k>1\), [C979 v5, (1)](Yin_C_G0979_v5.md#statement) for \(Z=P\) puts the first difference on the right at order \(O(d/\Psi(\log(1/(2\mu))))\) as \(\mu\to0^+\).
Indeed at every primitive rotation the two root lists are disjoint by the hypothesis on the degrees of powers, the stabilizer is trivial, \(D_k=2d\) and \(M_k=2\mu\).
The first index in the bound of C979 is exactly the least \(j\ge1\) with \(k\nmid j\) and \([X^j]P\ne0\), since the coefficient is multiplied by \(1-z^j\) in the difference and \(Q_2(zX)\) has constant term one.
The first minor with the cofactor row is \(A Q_2(zX)/Q_1-B=(P(X)-P(zX))Q_2(zX)\), with the same order.

To use the comparison row \((1,Q_2(zX)/Q_1,C_0/Q_1)\) in C972 v2, both ratios would need integral Taylor series and would have to be holomorphic and zero-free in the open disk at every embedding.
Even integrality of \(C_0\) and measure zero of the cofactors leave its measure uncontrolled.
For \(u=z=-1\) take \(Q_1=(1-X^2)^a,\ Q_2=(1+X^2)^a\) with \(a\) a positive integer.
They are coprime, have equal reductions modulo two and give integral \(C_0,C\).
For the row \((Q_1,Q_2,C_0)\) compare with \((1,1,1)\) over \(\mathbb Q\), again with scalars \((1,-1,2)\) and \(r=0\).
The minor \(Q_1-Q_2\) has first term \(-2aX^2\).
By [C972 v2, (2)](Yin_C_G0972_v2.md#statement), \(\log(2a)\ll1+m(C_0)\).
Hence \(m(C_0)\to\infty\), and the constant term one forces interior zeros for large \(a\) by Jensen.
The denominator \(Q_1\) has no interior zeros to cancel them.

<a id="cancellation"></a>
## Nontorsion roots can survive when the rotation quotient is one

For \(z=-1\) and a primitive sixth root \(u\), take
\[
           Q_1=1,\qquad Q_2=P_-^2(1+tX^2),\qquad t\in\{1,-1\}.
\]
Choose \(t\) so that \([X^2](P P_-)+t\ne0\), which excludes at most one sign.
Here \(m(Q_2)=2\mu\) and \(1-u=\bar u\) is a unit.
We obtain
\[
       R=P P_-(1+tX^2),\qquad T=R^2,\qquad S=1,
       \qquad C/P=u+\bar u R .
\]
Indeed \(1/(1-u)=u\) and \(-u/(1-u)=\bar u\).
The cofactor difference has order two by the choice of sign.
The normalized common divisor of \(A,B,C\) is \(P\), leaving the integral row \((1,R,u+\bar u R)\) over \(\mathbb Z[u]\), with constant terms one.
The nontorsion roots of \(P\) remain in \(R\).
The expression \(FG=(P P_-)^2(1+tX^2)\) is even, so negation preserves all its nontorsion multiplicities.
This violates the rotation hypothesis of C979 v5 for \(FG\), despite the degree preservation for every power of a root of \(P\).

In fact \(D=u+\bar u R\) also has a root off the unit circle.
Let \(n=\deg R\).
Then \(X^n R(1/X)=tR(X)\), and \(D\) has degree \(n\), leading coefficient \(t\bar u\) and constant one.
If all roots of \(D\) had modulus one, \(X^n\overline D(1/X)\) would have the same roots with multiplicities and would equal \(tuD(X)\) by its constant term.
Expansion would give
\[
                      t(u-1)R=t u^2-\bar u X^n .
\]
All roots on the right have modulus one, contradicting the roots of \(P\) in \(R\) and \(m(P)>0\).
The three reduced polynomials are pairwise nonproportional because \(R\) is nonconstant and both scalars in \(D=u+\bar u R\) are nonzero.
They have no common nonconstant divisor and are defined over a cyclotomic field.
The [three-line bound in C978 v8, (1)](Yin_C_G0978_v8.md#statement) with relative degree one therefore gives
\[
                       \max_\tau m(D^\tau)\ge\epsilon_1-2\mu ,
\]
where \(\epsilon_1>0\) is its constant at that degree and \(\tau\) runs through the embeddings of \(\mathbb Q(u)\).
The sum in that result is positive since \(m(R)=2\mu\).
This example concerns the possible disappearance of the change in \(S\) when the cofactors themselves have nontorsion roots.

<a id="placements"></a>
## The remaining test for arbitrary placements

Return to (8)–(10), allowing all choices in (8) with no upper bound on \(M_j\).
The quotient \(S_N=U_N^2\) is independent of these choices.
For \(s>0\) the identity for the maximum of two real numbers gives
\[
 \big\|\log|R(e^{-s}\,\cdot)|\big\|_{L^1(\nu)}
          =2h_s(A,B)-m_s(A)-m_s(B)\le2h_s(A,B).
\]
Since \(S_N=R/R_-\), the triangle inequality, invariance under negation and (12) imply
\[
 \sup_{L\in\mathbb R,\ L\ge2}
   \frac{\big\|\log|S_N(e^{-1/(LN)}\,\cdot)|\big\|_{L^1(\nu)}}
        {1+\log L}
       \ll 1+2\mu+m(C).                                                \tag{16}
\]
The bound holds for every admissible placement at the chosen \(P,N\).
The proof of (6) leaves open the case where the largest index of \(V\) divided by \(N\) is unbounded.
In particular (12) and (16) give necessary conditions on a proposed construction with bounded third measure.
They provide no upper construction for the unrestricted problem.

For every hypothetical sequence of strict records \(P_i\) of degrees \(d_i\) with \(0<m(P_i)\to0\), write \(S_{i,N}\) for the corresponding \(S_N\) on the tail where the hypotheses on \(P\) hold.
Does one have
\[
 \lim_{i\to\infty}
 \inf_{\substack{N\in\mathbb Z,\ N\ {\rm odd}\\N\ge\max(5,d_i)}}
 \ \sup_{\substack{L\in\mathbb R\\ L\ge2}}
 \frac{\big\|\log|S_{i,N}(e^{-1/(LN)}\,\cdot)|\big\|_{L^1(\nu)}}
      {1+\log L}
                  =+\infty\,?
\]
An affirmative answer would force divergence of \(m(C)\) for every choice of \(N\) and every placement in (8) along every such sequence.
Failure would give a subsequence and a choice of odd \(N\) on it with the displayed suprema bounded.
An upper bound on the measure of the third polynomial would still require a separate argument.

## Assessment history

### Decision arbitrary-contact-and-a-fixed-range

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:09 |
| status | proved |
| reason | I accept (1) through (16) and the scope examples after R2825. I checked the leading coefficient and reversal for each sign, the odd order left by cancellation and the degree counted after removing common factors. Using a constant sequence of zero-measure pairs gives the finite bound on the signed exponents. The divergence proof (6) requires a fixed relative interval. The test in (16) applies without that condition and does not settle the question of arbitrary placements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C979 v7](#statement) | Integral cyclotomic completion at prescribed odd order, growth of the third measure for a fixed relative range and a necessary test without a range restriction. |
| argument | [Integral products](#construction) | Coprimality, normalization, parity and repeated factors. |
| argument | [Two orders](#orders) | The determinant and the change under negation. |
| argument | [Surviving degree](#degree) | Quantitative lower bound for the full weighted support. |
| argument | [Radial estimate](#comparison) | Analytic row, cancellation and comparison with the cofactor quotient. |
| argument | [Signed exponents](#window) | Coefficient estimate and inversion on the finite interval. |
| argument | [Cofactor comparison](#separation) | Separating the two first differences and the uncontrolled cost. |
| argument | [Unchanged rotation](#cancellation) | An example with nontorsion factors left in the reduced row. |
| argument | [Arbitrary placements](#placements) | Necessary estimate (16) and the open test. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Eventual hypotheses on strict records. |
| dependency | [C917 v22](Yin_C_G0917_v22.md#euler) | Formal Euler expansion and its integral recursion. |
| dependency | [C147 v130](Yin_C_G0147_v130.md#coordinates) | Finite cyclotomic expansion and inversion by divisors. |
| dependency | [C979 v5](Yin_C_G0979_v5.md#statement) | Detection of a change at the primitive rotation. |
| dependency | [C972 v2](Yin_C_G0972_v2.md#statement) | Comparison with the analytic row and the leading coefficient cost. |
| dependency | [C972 v1](Yin_C_G0972_v1.md#statement) | Finite support estimate applied to the constant sequence. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | The gap in the example with unchanged rotation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure and probability normalization. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Factorization of binomials and irreducibility over the rationals. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula for the radial estimates. |
| support | [R2681](../audits/reviews/Yin_R_G2681_v1.md#finding) | Review of the rotation estimate. |
| support | [R2633](../audits/reviews/Yin_R_G2633_v1.md#finding) | Review of the bound on coefficients. |
| support | [R2634](../audits/reviews/Yin_R_G2634_v1.md#finding) | Review of the analytic comparison. |
| review | [R2825](../audits/reviews/Yin_R_G2825_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-contact-and-a-fixed-range)
