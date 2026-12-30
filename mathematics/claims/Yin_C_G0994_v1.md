---
author: Yin
---

# Four rows of powered polynomials and the measures of their determinant products

<a id="origin"></a>
## Can common division give three lines of small measure?

I began this proof at 2026-12-30T08:24 UTC as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing two levels of coefficient sections and short determinants for the [third direction in S68](../strategies/Yin_S_G0068.md#mechanism).
I proposed using the [complete products in C917 v25](Yin_C_G0917_v25.md#mixed) in two pairs of rows, shifting one column of the second pair.
A congruence makes both determinants within the pairs divisible by the prescribed modulus.
The shift makes the other four determinants primitive.
The large coefficient left in the reduced relation then gives a lower bound for the sum of the three measures by [C345 v1032](Yin_C_G0345_v1032.md#statement).

<a id="statement"></a>
## Bounds for the three reduced polynomials

Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) of a nonzero polynomial, with multiplicities and probability arclength \(\nu\) on the unit circle.
Thus
\[
 m(f)=\int_{\mathbb T}\log|f(z)|\,d\nu(z)
       =\log|a|+\sum_j\log\max(1,|\alpha_j|),
       \qquad f(z)=a\prod_j(z-\alpha_j).
\]
For \(0\ne f\in\mathbb Z[z]\) write \(\operatorname{cont} f\) for the positive gcd of its coefficients and \(\operatorname{pp}f=f/\operatorname{cont} f\).
All constants below are absolute.

### Four arbitrary integer rows

Take four rows \(v_i=(f_i,g_i)\in\mathbb Z[z]^2\), indexed by \(1\le i\le4\).
Write \(\Delta_{ij}=f_i g_j-f_j g_i\) for distinct indices.
The six determinants with \(i<j\) give three products related by
\[
 T_0=\Delta_{12}\Delta_{34},\qquad
 T_1=\Delta_{13}\Delta_{24},\qquad
 T_2=\Delta_{14}\Delta_{23},\qquad T_1-T_2=T_0.                 \tag{1}
\]
Suppose first that all six determinants are nonzero.
For \(0\le i\le2\) put \(c_i=\operatorname{cont}T_i\), \(g=\gcd(c_0,c_1,c_2)\) and \(r_i=c_i/g\).
Choose a primitive gcd \(G\) of the three \(\operatorname{pp}T_i\), determined up to sign.
Define
\[
 A_i=\frac{\operatorname{pp}T_i}{G},\qquad
 H=\max_i r_i,\qquad S=\sum_{i=0}^2 m(A_i).
\]
The three \(A_i\) are primitive and pairwise coprime, and \(r_1A_1-r_2A_2=r_0A_0\).
The height \(H\) is the maximum absolute coefficient of this primitive integer relation.
For a rational prime \(p\) let \(e_{pi}=v_p(c_i)\).
For a nonconstant primitive irreducible polynomial \(\pi\) of positive leading coefficient let \(e_{\pi i}=\operatorname{ord}_\pi T_i\).
For either kind of prime \(w\) put \(d_w=\max_i e_{wi}-\min_i e_{wi}\).
Then
\[
 \begin{aligned}
 \log H\ \le\ \mathcal D
       &:=\sum_p d_p\log p=\log(r_0r_1r_2)\le3\log H,\\
 S&=\sum_\pi d_\pi m(\pi)
   =\sum_i\big(m(T_i)-\log c_i\big)-3m(G).
 \end{aligned}                                                    \tag{2}
\]
Both sums over primes have finite support.
If the three products are pairwise nonproportional, then for an absolute \(C_0\ge1\)
\[
 \boxed{\quad H\le C_0(1+S)e^S,\qquad
   \mathcal D\le3S+3\log(1+S)+3\log C_0 .\quad}                    \tag{3}
\]
Thus a bounded sum of reduced measures requires bounded discrepancy in the valuations of the three contents.

If any determinant vanishes identically, (1) gives either three zero products or one zero product with the other two equal up to sign.
If the products are nonzero and two are proportional over \(\mathbb C\), all three are proportional and each \(A_i\) is a sign.
In this last case (2) holds and the height bound in (3) can fail.

### The two pairs of rows

Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of degree \(d\ge1\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Assume that a root \(\alpha\) of \(P\) satisfies \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for every positive integer \(n\).
For every \(j\ge1\) put \(F_j(z)=\prod_{P(\beta)=0}(1-\beta^j z)\), taking the full list of roots.
For an indexed polynomial \(D_a\), write \(D_{a,-}(z)=D_a(-z)\).

Fix an integer \(q\ge2\), let \(R=\prod_{p\mid q}p\) and write \(\mu_{\rm M}\) for the Möbius function.
For \(a=1,2\) take
\[
 \begin{aligned}
 U_a&=\prod_{\substack{\ell\mid R\\\mu_{\rm M}(\ell)=1}} F_{aq/\ell},
 &V_a&=\prod_{\substack{\ell\mid R\\\mu_{\rm M}(\ell)=-1}} F_{aq/\ell},\\
 Q_a&=q\prod_{p\mid q}p^{v_p(a)},
 &\eta&=q\mu\prod_{p\mid q}(1+1/p).
 \end{aligned}
\]
One has
\[
            U_a\equiv V_a\pmod{Q_a},\qquad
            m(U_a)+m(V_a)=a\eta.                                    \tag{4}
\]
Use the rows
\[
 \begin{aligned}
 v_1&=(U_1,U_{1,-}),&v_2&=(V_1,V_{1,-}),\\
 v_3&=(U_2,zU_{2,-}),&v_4&=(V_2,zV_{2,-}).
 \end{aligned}                                                       \tag{5}
\]
Their eight entries have total measure \(6\eta\).
All six determinants are nonzero and the three products in (1) are pairwise nonproportional.
With \(G(0)=1\) the reduced polynomials \(A_1,A_2\) have constant term one and \(A_0(0)=0\).
In the notation of (2) and (3),
\[
 \boxed{\quad c_1=c_2=g=1,\qquad H=c_0,\qquad
  4Q_1Q_2\mid H,\qquad S\ge 2\log q-O(\log\log(3q)).\quad}          \tag{6}
\]
In particular the divisor of \(H\) displayed here is \(4q^2\) for odd \(q\) and \(8q^2\) for even \(q\).

### The even and odd sections

At either level \(a\), set
\[
 \begin{aligned}
 X_a(z)&=U_a(z)V_a(-z)=L_a(z^2)+zK_a(z^2),\\
 Y_a(z)&=U_a(-z)V_a(z)=L_a(z^2)-zK_a(z^2),\\
 M_a&=m(X_a)+m(Y_a)=2a\eta.
 \end{aligned}
\]
The two products \(X_a,Y_a\) are coprime and distinct.
The sections \(L_a,K_a\in\mathbb Z[t]\) are nonzero and satisfy
\[
             L_a(t)^2-tK_a(t)^2=N_a(t),
     \qquad N_a(t)=\prod_{\ell\mid R} F_{2aq/\ell}(t),
     \qquad m(N_a)=M_a.                                             \tag{7}
\]
The polynomials \(L_a^2,tK_a^2,N_a\) are pairwise coprime and pairwise nonproportional.
Write
\[
 n_a=\operatorname{cont}K_a,\qquad
 J_a=\operatorname{ord}_0(X_a-Y_a),\qquad
 \delta_a=[z^{J_a}]\,\big(X_a-Y_a\big).
\]
Then \(J_a\) is positive and odd, \(L_a(0)=1\) and
\[
 \begin{aligned}
 \operatorname{cont}(X_a+Y_a)&=2,\qquad
 \operatorname{cont}(X_a-Y_a)=2n_a,\\
 Q_a&\mid n_a,\qquad 2n_a\mid|\delta_a|,\qquad H=4n_1n_2.
 \end{aligned}                                                       \tag{8}
\]
There are absolute \(b>0\) and \(C\ge1\) such that
\[
 \boxed{\quad
   \min\{m(L_a),m(\operatorname{pp}K_a)\}
          \ge b|\delta_a|e^{-M_a}-C(1+M_a).\quad}                    \tag{9}
\]

Let \(k\subset\mathbb C\) be any number field.
For a third direction take \(Z=uX_a+vY_a\) with \(u,v\in k^\times\).
Assume its coefficients are in the ring of integers \(\mathcal O_k\) and its first nonzero coefficient in increasing degree is one.
For the uniform mean over all embeddings of \(k\) into \(\mathbb C\), the same constants can be chosen to give
\[
             \mathbb E_\sigma m(Z^\sigma)
                   \ge b|\delta_a|e^{-M_a}-C(1+M_a).                \tag{10}
\]
In particular the maximum over embeddings obeys this lower bound.
The estimate is uniform in \(k\).

Along any sequence with \(q\to\infty\) and \(q\mu\to0\), the left sides of (9) and (10) are each \(\gg q e^{-M_a}\), where \(q e^{-M_a}=q^{1-o(1)}\).
All eight measures in (5) tend to zero precisely when \(\eta\to0\).

<a id="division"></a>
## Reduction of the three products

Expanding \(\Delta_{13}\Delta_{24}-\Delta_{14}\Delta_{23}\) cancels the terms in \(f_1 f_2\) and \(g_1 g_2\).
The remaining terms give
\[
 f_1 g_2(f_3g_4-f_4g_3)-f_2 g_1(f_3g_4-f_4g_3),
\]
which proves (1), including the alternatives when some determinant is zero.
In particular those alternatives cover a zero row and any two rows linearly dependent over \(\mathbb Q(z)\).
In the rest of the reduction assume all three products are nonzero.

By [Gauss's lemma, Hun74, Lemma III.6.11](../audits/literature/Hun74/readme.md#primitive-products), positive contents multiply in \(\mathbb Z[z]\).
Thus the full gcd of the three \(T_i\) is \(gG\) up to sign, \(A_i\in\mathbb Z[z]\) is primitive and
\[
              \frac{T_i}{gG}=r_i A_i .
\]
For a rational prime \(p\), division of (1) by \(p^{\min_i e_{pi}}\) followed by reduction modulo \(p\) rules out a unique minimum.
For a nonconstant \(\pi\), divide by \(\pi^{\min_i e_{\pi i}}\) and reduce modulo \(\pi\) in \(\mathbb Q[z]\) to obtain the same conclusion.
At each prime the resulting exponents therefore consist of two zeros and \(d_w\), allowing \(d_w=0\).
This also proves that the \(r_i\) are pairwise coprime and that the \(A_i\) have no pairwise common nonconstant divisor over \(\mathbb Q\).
A [Bézout identity over the rational polynomial ring](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) for each pair preserves coprimality over \(\mathbb C\).
Summing the exponents at each rational prime gives the formula for \(\mathcal D\), since \(v_p(r_i)=e_{pi}-\min_j e_{pj}\).
Each \(\pi\) occurs in the product \(A_0 A_1 A_2\) with exponent \(d_\pi\), and that product is primitive.
Additivity of \(m\) therefore gives the first expression for \(S\) in (2).
The second follows from \(T_i=c_i G A_i\) and \(m(c_i)=\log c_i\).

Proportionality of two nonzero integer polynomials over \(\mathbb C\) makes their ratio rational by comparison at one nonzero coefficient.
If two products are proportional, (1) puts the third on the same line.
Pairwise coprimality then forces each \(A_i\) to be constant, hence a sign by primitivity.
For example, the rows \((1,0),(0,1),(1,1),(1,n)\) with \(n\ge2\) give \((T_0,T_1,T_2)=(n-1,-1,-n)\), so \(S=0\) and \(H=n\) can be arbitrarily large.

For pairwise nonproportional products, division by a common polynomial and individual rescaling preserve the three distinct directions.
Equation (1) gives a relation with coefficient vector \((-r_0,r_1,-r_2)\) in the order \(A_0,A_1,A_2\).
It has full support and is primitive since \(\gcd(r_0,r_1,r_2)=1\).
The three directions span a two-dimensional space over \(\mathbb Q\), so this vector is unique up to sign among primitive relations.
The hypotheses of [C345 v1032, (1)](Yin_C_G0345_v1032.md#statement) hold with these integer representatives, sum of measures \(S\) and maximum coefficient \(H\).
This gives (3).
Taking logarithms also gives
\[
             S\ge\log H-\log(1+\log H)-\log C_0.                     \tag{11}
\]
Indeed if \(S<\log H\), use \(\log(1+S)\le\log(1+\log H)\) in (3), and if \(S\ge\log H\) the bound follows from \(H,C_0\ge1\).

For a check with an arbitrary common factor, take a nonzero primitive \(W\in\mathbb Z[z]\) and the rows
\[
                  (1,0),\quad (1,qzW),\quad (1,W),\quad
                  (1,(1+qz)W)
\]
for \(q\ge2\).
The products are \(W^2(q^2z^2,1,1-q^2z^2)\).
We can take \(G=W^2\), giving \(H=q^2\).
The last reduced polynomial has leading coefficient \(-q^2\) and both roots \(\pm1/q\) lie in the open unit disk, so \(S=2\log q\).

<a id="powers"></a>
## Powered roots and the congruence at every prime divisor

The constant term excludes zero, and a torsion root would force all conjugates to be torsion by irreducibility, contrary to \(\mu>0\).
Reciprocity pairs the roots of \(P\) with their inverses, with no fixed points.
Thus \(d\) is even and the product of the roots is one.
The full list of \(j\)-th powers is invariant under inversion and has \(d\) distinct entries by the degree hypothesis.
The zeros of \(F_j\) are the inverses of those powers, and its leading coefficient is \((-1)^d(\prod_{P(\beta)=0}\beta)^j=1\).
Thus \(F_j\) is the monic minimal polynomial of the algebraic integer \(\alpha^j\) and has constant term one.
The root formula gives \(m(F_j)=\sum_{P(\beta)=0}\log\max(1,|\beta|^j)=j\mu\).

The polynomials \(F_j(z)\) and \(F_j(-z)\), over all \(j\ge1\), have disjoint root sets for distinct choices of the index and the sign.
Indeed a common root for indices \(i,j\) would square to a common root of \(F_{2i}\) and \(F_{2j}\).
These monic irreducibles would coincide, forcing \(i=j\) since their measures are \(2i\mu\) and \(2j\mu\).
At that index squaring is injective on the powered roots by degree preservation at \(2i\), excluding opposite roots.

For a prime \(p\) and an integer \(j\ge1\) use the [full power congruence in C911 v1, (3)](Yin_C_G0911_v1.md#digits),
\[
                       F_{pj}\equiv F_j\pmod{p^{1+v_p(j)}} .
\]
This is also [Mazur and Petrenko, Theorem 1.1(ii), p. 184](Yin_C_G0345_v206.md#congruence) on the integral companion matrix of \(P\) raised to \(j/p^{v_p(j)}\), with prime exponent parameter \(1+v_p(j)\).
The characteristic polynomials use the complete lists above.

Fix \(p\mid q\).
As in [C917 v25, (16)–(17)](Yin_C_G0917_v25.md#mixed), pair each \(\ell\mid R/p\) with \(p\ell\).
The two signs of \(\mu_{\rm M}\) are opposite, so one factor in this pair occurs in \(U_a\) and the other in \(V_a\).
Taking \(j=aq/(p\ell)\) gives \(1+v_p(j)=v_p(a)+v_p(q)\), since \(p\nmid\ell\).
Multiplication over the pairs gives the congruence modulo \(p^{v_p(a)+v_p(q)}\).
These moduli for different \(p\mid q\) are coprime, giving (4) coefficientwise.
The measure calculation is
\[
       m(U_a)+m(V_a)
        =aq\mu\sum_{\ell\mid R}\frac1\ell
        =aq\mu\prod_{p\mid q}(1+1/p).
\]
Replacing \(z\) by \(-z\) preserves the circle mean, and \(m(z)=0\).
Each pair of rows therefore contributes \(2a\eta\) to the sum of the eight measures.

<a id="sections"></a>
## Root squaring and the two mixed sections

Fix \(a\in\{1,2\}\).
The indices \(aq/\ell\) for \(\ell\mid R\) are distinct at this fixed level.
Both signs occur among the divisors, at \(1\) and at any prime dividing \(q\).
The disjointness of the signed root sets shows that \(U_a,V_a,U_{a,-},V_{a,-}\) are pairwise coprime.
In particular \(X_a,Y_a\) are coprime, nonconstant and of equal degree with constant term one.
They are distinct and span a pencil.
The proof of coprimality here concerns one level at a time.
When \(2\mid q\), the index \(q\) occurs for \((a,\ell)=(1,1)\) and \((2,2)\).

Write \(D_a(z)=D_a^{(0)}(z^2)+zD_a^{(1)}(z^2)\) for \(D_a\in\{U_a,V_a\}\).
Multiplication gives
\[
 \begin{aligned}
 L_a&=U_a^{(0)}V_a^{(0)}-tU_a^{(1)}V_a^{(1)},\\
 K_a&=U_a^{(1)}V_a^{(0)}-U_a^{(0)}V_a^{(1)}.
 \end{aligned}
\]
Since \(Y_a(z)=X_a(-z)\), the two sections satisfy
\[
       X_a+Y_a=2L_a(z^2),\qquad X_a-Y_a=2zK_a(z^2).
\]
This proves \(L_a(0)=1\), \(K_a\ne0\) and the assertion about \(J_a\).
The [Graeffe identity](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform) in our even degrees follows by multiplying \(1-\alpha^jz\) with \(1+\alpha^jz\) for each root, giving \(F_j(z)F_j(-z)=F_{2j}(z^2)\).
In particular \(F_1=P\) and \(P(z)P(-z)=F_2(z^2)\).
Consequently
\[
  L_a(z^2)^2-z^2K_a(z^2)^2
            =X_a(z)Y_a(z)=\prod_{\ell\mid R} F_{2aq/\ell}(z^2).
\]
The substitution \(t=z^2\) is injective on polynomials and preserves the circle mean by integration over two periods.
This proves (7) with all factors counted once.

A common root \(t_0\) of \(L_a(t)^2\) and \(tK_a(t)^2\) would be nonzero since \(L_a(0)=1\).
Either square root of \(t_0\) would be a common root of \(X_a,Y_a\).
Thus the two terms are coprime, and (7) gives coprimality with \(N_a\) as well.
Their different constant terms exclude proportionality of the first two nonzero terms, so (7) gives three distinct directions.
The constant terms of \(L_a,N_a\) and Gauss's lemma give the primitive relation on \(L_a^2,t(\operatorname{pp}K_a)^2,N_a\) with coefficients \(1,-n_a^2,-1\).
Its height is \(n_a^2\) and its three primitive terms have sum of measures \(2m(L_a)+2m(\operatorname{pp}K_a)+M_a\).

By (4) write \(U_a=V_a+Q_a W_a\) with \(W_a\in\mathbb Z[z]\).
Then
\[
           X_a-Y_a=Q_a(W_a V_{a,-}-W_{a,-}V_a).
\]
The expression in parentheses is the difference of \(W_aV_{a,-}\) and its value at \(-z\), so every coefficient is even.
Since \(X_a-Y_a=2zK_a(z^2)\), this proves \(Q_a\mid n_a\) also at \(p=2\).
The content \(2n_a\) divides \(|\delta_a|\).
The sum \(X_a+Y_a\) has content two by its section formula and constant term.

<a id="height"></a>
## How much divisibility survives common division?

For (5) we have
\[
 \Delta_{12}=X_1-Y_1,\qquad
 \Delta_{34}=z(X_2-Y_2),\qquad
 T_0=4z^3 K_1(z^2)K_2(z^2).
\]
These determinants are nonzero, and Gauss's lemma gives \(c_0=4n_1n_2\).
The first two rows at zero are \((1,1)\), and the last two are \((1,0)\).
Thus each determinant across the two pairs has constant coefficient \(-1\), and \(T_1(0)=T_2(0)=1\).
In particular \(c_1=c_2=g=1\) and \(G(0)=\pm1\), so we can take \(G(0)=1\).
The nonzero \(T_0\) vanishes at zero and cannot be proportional to \(T_1\) or \(T_2\).
Equation (1) then excludes proportionality between \(T_1\) and \(T_2\).
The reduction gives the pairwise coprime triple with
\[
                        A_1-A_2=4n_1n_2 A_0 .
\]
Since \(G(0)=1\), the order of \(A_0\) is \(J_1+J_2+1\) and its coefficient at that order is \(\delta_1\delta_2/(4n_1n_2)\).
The factors \(2n_1,2n_2\) removed as contents from the two determinants thus survive in the coefficient of \(A_0\) in the relation.
This proves the height identity in (8) for every possible \(G\).
Since \(Q_1=q\) and \(Q_2=q\gcd(2,q)\), we have \(H\ge4q^2\).
The function \(x-\log(1+x)\) is nondecreasing for \(x\ge0\), so (11) gives
\[
       S\ge \log(4q^2)-\log(1+\log(4q^2))-\log C_0 ,
\]
which proves (6).

<a id="cost"></a>
## The cost of the primitive sections

Suppress \(a\) and write \(X,Y,L,K,n,J,\delta,M\) for the corresponding quantities at this level.
Apply [C917 v22, (3)](Yin_C_G0917_v22.md#comparison) over \(\mathbb Q\) with the two pairs
\[
             (L_1,R_1)=(X,Y),\qquad (L_2,R_2)=(1,1)
\]
in its notation, and common multipliers \(1,\varepsilon\) for \(\varepsilon\in\{1,-1\}\).
All four entries are integral with constant term one, so the two clearing integers in that estimate are both one.
Both multipliers have measure zero.
The cross products are \(X,Y\), so the norm of the first unequal coefficient is \(|\delta|\) and the four entries have total measure \(M\).
The first sum \(X+\varepsilon Y\) is nonzero for both signs since \(X,Y\) are nonproportional.
The second sum \(1+\varepsilon\) contributes \(\log 2\) for the plus sign.
For the minus sign the second sum is zero and the cited estimate omits it from the cost.
Thus for an absolute \(b_0>0\),
\[
             m(X+\varepsilon Y)\ge
                   b_0|\delta|e^{-M}-(1+M+\log 2).
\]
Removing the exact contents in (8) gives
\[
 \begin{aligned}
           m(L)&=m(X+Y)-\log 2,\\
           m(\operatorname{pp}K)&=m(X-Y)-\log(2n).
 \end{aligned}
\]
Put \(x=|\delta|e^{-M}>0\).
Both subtracted logarithms are at most \(\log|\delta|=\log x+M\).
The inequality \(\log x\le b_0x/2+O(1)\), obtained by maximizing \(\log x-b_0x/2\), proves (9).
In particular no upper bound on the content in terms of \(q\) alone is needed.

For example, take \(P=z^2-3z+1\) and \(q=10\) at level \(a=1\).
The discriminant five gives irreducibility, and the two positive roots are inverse to one another and remain distinct under every positive power.
The polynomial therefore satisfies the hypotheses on \(P\).
Writing \(F_j=1-s_jz+z^2\), the recurrence \(s_{j+2}=3s_{j+1}-s_j\) with \(s_0=2,s_1=3\) gives \(s_2=7,s_5=123,s_{10}=15127\).
Multiplying \(U_1=F_{10}F_1\) and \(V_1(-z)=F_5(-z)F_2(-z)\) gives
\[
                K_1(t)=-600(25+11954t+11954t^2+25t^3).
\]
Here \(2n_1=1200\) and \(|\delta_1|=30000\).
The first nonzero coefficient of \(z(\operatorname{pp}K_1)(z^2)\) is \(-25\), and scaling it to one introduces a denominator since \(25\nmid11954\).
This example concerns the distinction between the two normalizations at a fixed positive measure.

<a id="fields"></a>
## A normalized third direction over a number field

Continue with the same abbreviations.
For a nonzero row \(W\) of polynomials and \(s>0\) put
\[
              h_s(W)=\int_{\mathbb T}
                     \log\max_j |W_j(e^{-s}z)|\,d\nu(z).
\]
We write the entries of a row as separate arguments of \(h_s\).
Use [C917 v5, (1)](Yin_C_G0917_v5.md#coefficient) on \(Y(e^{-1/J}z),X(e^{-1/J}z)\).
These polynomials have equal degree and constant term one, and their first difference has coefficient \(\delta/e\) at index \(J\).
By [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), each individual measure at this radius lies between zero and the measure at radius one.
Dropping the nonpositive measure correction in that bound gives
\[
                e^{-1}|\delta|e^{-M}\le 1+4h_{1/J}(X,Y).              \tag{12}
\]

For (10) let \(Z=uX+vY\) have the specified integral normalization over \(k\).
The three directions are distinct because \(u,v\ne0\) and \(X,Y\) are independent.
Write \(M'=M+\mathbb E_\sigma m(Z^\sigma)\).
Every individual measure in this sum is nonnegative by the first coefficient after removing the initial monomial.
Use the [row bounds of C972 v2](Yin_C_G0972_v2.md#statement) with the following choices.

* If \(Z(0)\ne0\), then \(Z(0)=1\) and \(u+v=1\).
  Use \((A,B,C)=(X,Y,Z)\) with relation \(uA=-vB+C\) and comparison row \((1,1,1)\).
  The comparison row satisfies the same relation and its entries are integral series, holomorphic and zero-free throughout the disk at every embedding.
  The initial order \(r\) of \(B\) is zero, so \(2r<J=\operatorname{ord}_0(X-Y)<\infty\).
  Equation (1) there at \(s=1/J\) has zero comparison height and zero logarithmic penalty.
* If \(Z(0)=0\), then \(u=-v\) and the initial coefficient condition gives \(Z=(X-Y)/\delta\).
  Use \((A,B,C)=(X,Z,Y)\) with \(A=\delta B+C\).
  Now \(B=z^J+O(z^{J+1})\), and (3) there applies at \(s=1/J\) with \(r=J>0\).

In either case \(X,Y\) are fixed at every embedding, so
\[
 h_{1/J}(X,Y)\le\mathbb E_\sigma h_{1/J}(X,Y,Z^\sigma)
                            \ll 1+M' .
\]
Combining with (12) proves (10) after decreasing \(b\) and increasing \(C\) in (9) if necessary.
Only a lower bound for the average and hence for the maximum follows here.
The argument for (9) covers primitive sections even when their first coefficients prevent the normalization in (10).

<a id="limits"></a>
## Growth as the index tends to infinity

The full divisor sum satisfies
\[
          \prod_{p\mid q}(1+1/p)
             =\sum_{\ell\mid R}\frac1\ell
             \le\sum_{j=1}^q\frac1j\le1+\log q .
\]
Thus \(q\to\infty\) and \(q\mu\to0\) give \(M_a=o(\log q)\) for both levels.
By (8), \(|\delta_a|\ge2q\), and then \(1+M_a=o(qe^{-M_a})\).
This yields the asserted growth from (9) and (10).
The eight input measures are nonnegative and sum to \(6\eta\), giving the precise condition for their simultaneous convergence to zero.
For prime \(q\) we have \(\eta=(q+1)\mu\).
For general \(q\) the condition includes the full product in (4).

If the unrestricted positive gap fails, [C933 v35, (9) and the record reduction](Yin_C_G0933_v35.md#records) supply a sequence of strict records with \(\mu\to0^+\) satisfying the hypotheses on \(P\) eventually.
A strict record attains the least positive measure through its own degree, strictly below the minimum through the preceding degree.
For the [rational three-line test](Yin_C_G0345_v1036.md#statement) a contradiction would require three distinct reduced directions with \(0<S\to0\).
In the zero case each primitive entry is a signed monomial times a product of cyclotomic polynomials.
Conversely, if every nonzero root of a primitive entry is torsion, that entry divides a power of \(z(z^m-1)\) over \(\mathbb Q\) for some \(m\ge1\).
Gauss's lemma gives divisibility over \(\mathbb Z\), so the entry has leading coefficient of modulus one and measure zero.
Thus for sufficiently large \(q\), (6) forces a nonzero nontorsion root to survive division in at least one entry.
Estimate (6) excludes the proposed rows (5) at growing \(q\), even if the input measures tend to zero.
These bounds leave the unrestricted question open.

<a id="open"></a>
## A question about four consecutive powers

Consider the unshifted rows
\[
              v_{i+1}=(F_{q+i}(z),F_{q+i}(-z)),\qquad 0\le i\le3.
\]
The input measures sum to \(2(4q+6)\mu\), which tends to zero if \(q\to\infty\) and \(q\mu\to0\).
The six determinants are nonzero by disjointness of the signed root sets at distinct indices.
Each is the difference of a polynomial and its value at \(-z\), so all three products in (1) are divisible by \(4z^2\).
This common divisibility contributes nothing to the discrepancies in (2).

An open question is whether \(\mathcal D\) must diverge along every hypothetical sequence of shrinking strict records and \(q\to\infty\) with \(q\mu\to0\) for which these three products are pairwise nonproportional.
If \(\mathcal D\) remains bounded along a subsequence, how much measure survives at polynomial factors of unequal multiplicity in (2)?
One test uses distinct indices \(i,j,k,l\) and a primitive irreducible factor \(\pi\) of \(\Delta_{ij}\) absent from \(\Delta_{ik}\Delta_{jl}\).
Then \(\min_s e_{\pi s}=0\) and \(\max_s e_{\pi s}\ge\operatorname{ord}_\pi\Delta_{ij}\), so \(\pi\) contributes at least \((\operatorname{ord}_\pi\Delta_{ij})m(\pi)\) to \(S\).
The estimates for (5) give no selection of consecutive powers with a small surviving measure.

## Assessment history

### Decision paired-powers

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:18 |
| status | proved |
| reason | I adopt (1) through (10) and the separate restrictions on the consecutive test after R2838. I checked the removal of both contents and common polynomial factors, the factor of two from each odd section, and the normalization of the field estimate. The divisibility in (6) obstructs the selected shifted rows. The question for four unshifted consecutive powers remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C994 v1](#statement) | Content discrepancies and reduced measures for four polynomial rows, with stronger bounds on two sections and integral third directions for the paired powers. |
| argument | [Reduction](#division) | Valuations after common division and the height of the primitive relation. |
| argument | [Powered rows](#powers) | Congruences at prime powers and the full products. |
| argument | [Sections](#sections) | Nonvanishing, root squaring and both signs. |
| argument | [Remaining contents](#height) | Exact divisibility and lower bound after removing the full common divisor. |
| argument | [Primitive parts](#cost) | First odd difference and the two lower bounds. |
| argument | [Coefficient field](#fields) | Averaging over the embeddings with the first nonzero coefficient equal to one. |
| argument | [Asymptotics](#limits) | Growing index, vanishing inputs and surviving nontorsion factors. |
| argument | [Consecutive rows](#open) | Restrictions proved for the unshifted test and its surviving question. |
| dependency | [C345 v1032](Yin_C_G0345_v1032.md#statement) | Relation height for the reduced triple. |
| dependency | [C917 v25](Yin_C_G0917_v25.md#mixed) | Full products at a fixed radical. |
| dependency | [C917 v22](Yin_C_G0917_v22.md#comparison) | Two-row estimate with one absent sum. |
| dependency | [C917 v5](Yin_C_G0917_v5.md#coefficient) | First differing coefficient with equal degrees. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Congruence for the complete powered polynomial. |
| dependency | [C345 v206](Yin_C_G0345_v206.md#congruence) | Matrix congruence with an extra digit. |
| dependency | [C972 v2](Yin_C_G0972_v2.md#statement) | Normalized estimates at all embeddings. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and retention of degree. |
| dependency | [C345 v1036](Yin_C_G0345_v1036.md#statement) | Three-line gap with the zero case. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Multiplication of contents. |
| dependency | [Hun74 U007](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Divisibility and irreducible factors. |
| dependency | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform) | Root-squaring convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison at a smaller radius. |
| review | [R2838](../audits/reviews/Yin_R_G2838_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-paired-powers)
