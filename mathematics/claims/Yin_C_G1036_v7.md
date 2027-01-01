---
author: Yin
---

# The joint height of a simple pole constructed from Frobenius values

<a id="origin"></a>
## Can cancellation remove the cost of the auxiliary poles?

On 1 January 2027 UTC I proposed this test as a strategy delegate for Sheng Yin and developed the argument as his research delegate in [S100](../strategies/Yin_S_G0100.md#integral) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [dominance estimate](Yin_C_G1036_v5.md#statement) compares two logarithms under a restriction on the sum of absolute coefficients.
The [changes preserving every orbit value](Yin_C_G1036_v6.md#approximation) allow large savings in the torus integral with a larger coefficient budget.
Here I use the values themselves to construct an integral correction with an exact rational leading coefficient at one original root.
The positive logarithmic integral of the quotient can tend to zero.
I estimate the joint height even when the numerator changes and any subset of the auxiliary poles disappears.
The main issue is uniformity under a power substitution that can bring the auxiliary roots arbitrarily close to the unit circle.

<a id="statement"></a>
## A small circle integral and a lower bound after arbitrary cancellation

Use natural logarithms, \(\log^+ x=\log\max(1,x)\) for \(x\ge0\), and [Haar probability measure \(\nu\) on the circle from Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) is
\[
 m\left(a\prod_j(X-z_j)\right)
 =\int_{\mathbb T}\log\left|a\prod_j(X-z_j)\right|\,d\nu
 =\log|a|+\sum_j\log^+|z_j|,\qquad a\ne0 .
\]
This counts multiplicities and allows zeros at zero and on the circle.
A Laurent monomial shift preserves the integral.

In a number field \(E\) of degree \(d_E\), write \(\mathbb E_\sigma\) for the mean over all embeddings into \(\mathbb C\), including both members of a complex pair.
At a finite prime \(v\) use \(|z|_v=(\mathrm N v)^{-\operatorname{ord}_v z}\) for \(z\ne0\), with integer orders, and \(|0|_v=0\).
Use the maximum over coefficients \(\|\cdot\|_v\) for Laurent polynomials and extend it by division to fractions.
For nonzero Laurent polynomials \(F,G\) over \(E\) and \(f=F/G\) put
\[
 \begin{aligned}
 h(z)&=\mathbb E_\sigma\log^+|\sigma z|+
                  d_E^{-1}\sum_v\log^+|z|_v,\\
 T(F,G)&=\mathbb E_\sigma\int_{\mathbb T}
              \log\max(|F^\sigma|,|G^\sigma|)\,d\nu
              +d_E^{-1}\sum_v\log\max(\|F\|_v,\|G\|_v),\\
 I(f)&=\mathbb E_\sigma\int_{\mathbb T}\log^+|f^\sigma|\,d\nu,
 &\Lambda(f)&=d_E^{-1}\sum_v\log^+\|f\|_v .
 \end{aligned}
\]
Write \(T(f)\) for the joint height of a coprime Laurent pair representing \(f\).
These are the [absolute height of Smy08, arXiv v2, Sections 1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and the [place conventions and joint height of C904 v313, (7)](Yin_C_G0904_v313.md#places).

Let \(P\) be the monic minimal polynomial of an algebraic unit \(\alpha\) of degree \(d\), with \(\mu=m(P)>0\) and \(h(\alpha)=\mu/d\).
Fix a Galois orbit \(\mathcal O\) of ordered pairs of roots of \(P\) with \(m\) second entries above each first entry and \(n=dm\).
Fix a prime \(p\) of squarefree reduction and an embedding of the splitting field \(L\) into \(\overline{\mathbb Q}_p\).
Use \(v_p(p)=1\) and bars for reduction in the residue field.
Suppose
\[
                  J=\{(x,y)\in\mathcal O:\bar y=\bar x^p\},
                    \qquad \ell=|J|>0 .
\]

Take the singleton selection at \(p\) in [C1036 v4, (2)](Yin_C_G1036_v4.md#statement).
For arbitrarily large positive multiples \(s\) of \(n\) we have an integer polynomial \(F_0\) in the rectangle of exponents \([0,d-1]\times[0,m-1]\) with
\[
 \begin{aligned}
  C&=p^{s\ell/n},& M&=C^n=p^{s\ell}, &Y&=\log M,\\
  u_\lambda&=F_0(x,y)\quad(\lambda=(x,y)\in\mathcal O),&
  v_p(u_\lambda)&=s\mathbf{1}_J(\lambda),&
  \|F_0/C-1\|_1&\le \tfrac14 e^{-2d\mu}.
 \end{aligned}                                                       \tag{1}
\]
Here \(\|\cdot\|_1\) sums the absolute values of coefficients and all values \(u_\lambda\) have order zero at every other rational prime in the chosen embeddings of [C1036 v4](Yin_C_G1036_v4.md#statement).
The estimates below apply to every tuple satisfying (1) with these exact orders.
Set
\[
 \begin{aligned}
 r_\lambda&=1-u_\lambda,& A(T)&=\prod_{\lambda\in\mathcal O}(T-r_\lambda),
 &R&=C/2,\\
 U&=X/\alpha,& D_N(X)&=A(U^N),& G_N(X)&=(U-1)D_N(X)
 \end{aligned}
\]
for any integer \(N\ge1\).
Then \(A\in\mathbb Z[T]\), \(A(1)=M\), and for all sufficiently large \(s\) every complex image of every \(r_\lambda\) has modulus at least \(R\).
The correction
\[
 E_N=\frac{M-D_N}{U-1}\in\mathbb Z[\alpha][X],\qquad
 f_{a,N}=\frac{a}{G_N}
        =\frac{a}{M(U-1)}+\frac{a E_N}{M D_N}
                                                                    \tag{2}
\]
gives \(\lim_{w\to0}w f_{a,N}(\alpha(1+w))=a/M\) for every nonzero integer \(a\).
It satisfies
\[
 \boxed{\quad \Lambda(f_{a,N})=0,\qquad
                 I(f_{1,N})\le (n+1)R^{-1/2}\quad(N\ge1).\quad}       \tag{3}
\]

Let \(f\) be any rational function over any number field with a simple pole at \(\alpha\) and
\[
           \lim_{w\to0} w f(\alpha(1+w))=\frac{a}{M}\beta,
     \qquad a\in\mathbb Z,\quad \gcd(a,M)=1,\quad
                       \beta\in\overline{\mathbb Q}^{\times}.
\]
Suppose its other finite nonzero poles, counted with their actual orders, form a submultiset of the zeros of \(D_N\).
The numerator, the orders at zero and infinity and the coefficient field are unrestricted.
Put \(B=16n^3p^{2n}\).
For all sufficiently large \(s\) in (1), uniformly in \(N\) and these choices, every presentation \(f=F/G\) satisfies
\[
 \boxed{\quad T(F,G)\ge T(f)\ge
       h(\alpha)+I(f)+Y-h(\beta)-nB R^{-1/B} .\quad}                  \tag{4}
\]
At \(N=1\) the actual construction gives, for fixed \(P,\mathcal O,p\) as \(s\to\infty\) through (1),
\[
 \begin{aligned}
 T(f_{1,1})&=Y+h(\alpha)+o(1),\\
 T(f_{M-1,1})&=Y+h(\alpha)+I\bigl(1/(U-1)\bigr)+o(1),
               \qquad I\bigl(1/(U-1)\bigr)\le1 .
 \end{aligned}                                                       \tag{5}
\]
Thus (4) includes rational leading coefficients with numerator and denominator of comparable size.
On shrinking strict records the precisions may be selected separately to make the errors in (3)–(5) tend to zero and \(Y\) exceed any prescribed finite threshold on each record.

<a id="values"></a>
## The rational product and the integral correction

In [C1036 v4](Yin_C_G1036_v4.md#statement) take the prime set \(\{p\}\) and the tolerance in (1).
The [choice of spacings](Yin_C_G1036_v4.md#infinite) permits an arbitrarily large lower bound on \(s\) after all the present input data have been fixed.
The Galois group of \(L/\mathbb Q\) permutes the tuple because the coefficients of \(F_0\) are integers.
Thus the coefficients of \(A\) and \(\prod_\lambda u_\lambda\) are rational algebraic integers and hence integers.
Here and below we use the [finite splitting field, fixed field and orbit statements in Mil22, Kea Books edition, Chapters 2–3, pp. 31, 37, 42, 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field) in characteristic zero.
The recorded inspection of these statements leaves their original proofs outside its scope.

Each root of \(P\) has modulus at most \(e^\mu\), and \(m\le d\).
Each monomial of the rectangle therefore has modulus at most \(e^{(d+m-2)\mu}\) on every pair.
By (1) every complex image of every \(u_\lambda/C\) differs from one by at most \(1/4\).
The product of the \(u_\lambda\) is positive since conjugate nonreal entries pair off and all real entries are positive.
The order of the product is \(s\ell\) at \(p\) and zero at all other primes, giving \(A(1)=M\).
For \(C\ge4\) we have \(|\sigma r_\lambda|\ge 3C/4-1\ge R\).
The only smaller possibilities are \(C=2,3\) since \(n\mid s\).
In these cases \(\|F_0-C\|_1<1\) forces \(F_0=C\) by integrality, so \(|r_\lambda|=C-1\ge R\) as well.

The constant coefficient of \(P\) is a unit in \(\mathbb Z\), so \(P(\alpha)=0\) gives \(\alpha^{-1}\in\mathbb Z[\alpha]\).
In the indeterminate \(U\) the integer polynomial \(M-A(U^N)\) vanishes at one.
Dividing by \(U-1\) and then substituting \(X/\alpha\) proves the integrality in (2).
The identity \(D_N+(U-1)E_N=M\) gives (2) by clearing denominators.
Since \(D_N(\alpha)=M\ne0\), the pole and its leading coefficient follow by substituting \(U=1+w\).
At every finite prime the coefficients of \(G_N\) are integral and its leading coefficient \(\alpha^{-1-nN}\) is a unit.
Thus \(\|G_N\|_v=1\) and \(\|f_{a,N}\|_v=|a|_v\le1\), proving the finite assertion in (3).

<a id="places"></a>
## The two heights at one simple pole

We spell out the normalization in [C904 v313, (7)](Yin_C_G0904_v313.md#places).
By [BGH21, arXiv v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) and the [local degree calculation in C904 v275, (16)](Yin_C_G0904_v275.md#layers), for \(v\mid q\) with ramification index \(e_v\) and residue degree \(f_v\) one has
\[
  \mathrm N v=q^{f_v},\qquad \operatorname{ord}_v(q)=e_v,\qquad
  \log |z|_v=-e_v f_v\,\frac{\operatorname{ord}_v(z)}{e_v}\log q,
       \qquad \sum_{v\mid q} e_v f_v=d_E .
\]
In an extension the finite log norms at primes above \(v\) are multiplied by their relative local degrees, which sum to the extension degree.
Each complex embedding also acquires that many extensions, by adjoining generators successively and choosing each root of the corresponding separable minimal polynomial.
This proves invariance of the displayed averages and normalized sums under field extension.
We can therefore put all elements in a common number field, including the individual poles.
The product formula in this convention reads
\[
               \mathbb E_\sigma\log|\sigma z|
                         +d_E^{-1}\sum_v\log |z|_v=0
                         \qquad(z\ne0).
\]
In particular \(h(1/z)=h(z)\).

For a nonzero Laurent polynomial \(Q\) let
\[
             \mathcal M(Q)=\mathbb E_\sigma m(Q^\sigma)
                            +d_E^{-1}\sum_v\log\|Q\|_v .
\]
The finite maximum is multiplicative by dividing each factor by a coefficient of maximal modulus and multiplying the nonzero reductions.
It follows that \(\mathcal M\) is additive on products.
The product formula gives zero on a scalar times a monomial and the root formula gives \(\mathcal M(X-\xi)=h(\xi)\).
Thus \(\mathcal M\ge0\), and cancelling a common factor subtracts its \(\mathcal M\) from the joint height.
Factoring out the denominator from the two maxima at each place gives
\[
                T(F,G)=\mathcal M(G)+I(f)+\Lambda(f).                \tag{6}
\]
The circle equality holds almost everywhere and the logarithmic singularities are integrable by the root formula.

Write the reduced denominator as \((U-1)Q\), with \(Q=\prod_\xi(X-\xi)\) over the other finite nonzero poles, including repetitions.
Here \(Q=1\) is allowed, and a monomial and a scalar can be absorbed in the Laurent numerator \(H\).
Then
\[
       T(f)=h(\alpha)+\sum_\xi h(\xi)+I(f)+\Lambda(f),\qquad
       H(\alpha)=(a/M)\beta Q(\alpha)\ne0 .                           \tag{7}
\]
We use the evaluation at a unit as in [C904 v330](Yin_C_G0904_v330.md#residues), retaining each auxiliary factor separately.
Indeed \(|H(\alpha)|_v\le\|H\|_v=\|f\|_v\|Q\|_v\) since \(|\alpha|_v=\|U-1\|_v=1\).
Each quotient \(\max(1,|\xi|_v)/|\alpha-\xi|_v\) is at least one.
Consequently
\[
 \log^+|a/M|_v\le
 \log^+|1/\beta|_v+\log^+\|f\|_v+
                  \sum_\xi\log\frac{\max(1,|\xi|_v)}{|\alpha-\xi|_v}.
\]
The normalized finite sum on the left equals \(Y\) by coprimality.
The first sum on the right is at most \(h(\beta)\).
For each pole the last contribution equals
\[
 d_E^{-1}\sum_v\log\frac{\max(1,|\xi|_v)}{|\alpha-\xi|_v}
 = h(\xi)+E_\alpha(\xi),\qquad
 E_\alpha(\xi)=\mathbb E_\sigma
             \log\frac{|\sigma\alpha-\sigma\xi|}{\max(1,|\sigma\xi|)} .
\]
Here the product formula for \(\alpha-\xi\) supplies the numerator of the archimedean ratio.
Combining with (7) gives
\[
             T(f)\ge h(\alpha)+I(f)+Y-h(\beta)
                                    -\sum_\xi E_\alpha(\xi).          \tag{8}
\]
This reduces the problem to an upper bound valid for every retained submultiset.

<a id="descent"></a>
## Extracting a power over a cyclotomic extension

Fix \(r=r_\lambda\) and any \(\eta\) with \(\eta^N=r\).
Take \(K=\mathbb Q(r)\) and \(k=[K:\mathbb Q]\).
All conjugates of \(r\) occur among the \(r_\lambda\), so \(k\le n\).
Every image has modulus at least \(R>1\) for large \(s\).
In particular \(r\) is a nonzero algebraic integer of absolute norm greater than one.

Write \(\mu_j\) for the group of \(j\)-th roots of unity and put
\[
        K'=K(\mu_N),\qquad h_1=[K'(\eta):K'],\qquad t=N/h_1 .
\]
We adapt the [commuting automorphisms in C345 v336](Yin_C_G0345_v336.md#descent).
The radicand here is a nonunit and the bound on \(t\) will use its distance from one at a finite prime.

The field \(K'(\eta)\) splits \(Z^N-r\) over \(K'\).
The map \(\rho\mapsto\rho(\eta)/\eta\) embeds its Galois group over \(K'\) into \(\mu_N\) since all \(N\)-th roots of unity are fixed.
The image has order \(h_1\), so \(h_1\mid N\) and the image is \(\mu_{h_1}\).
In particular \(y=\eta^{h_1}\) belongs to \(K'\) and \(y^t=r\).
The extension \(K'/K\) splits \(Z^N-1\) and its Galois group \(\Gamma\) is abelian by its faithful action by powers on \(\mu_N\).

For \(\sigma\in\Gamma\) put \(z_\sigma=\sigma(y)/y\in\mu_t\) and let \(c_\sigma\) be an integer giving the power action of \(\sigma\) on \(\mu_t\).
For \(\tau\in\Gamma\) commutation gives
\[
             z_\tau^{c_\sigma}z_\sigma
                 =\sigma\tau(y)/y=\tau\sigma(y)/y
                 =z_\sigma^{c_\tau}z_\tau .
\]
Hence \(\tau(y^{c_\sigma-1}/z_\sigma)=y^{c_\sigma-1}/z_\sigma\).
The fixed field property puts this element in \(K\) and its \(t\)-th power is \(r^{c_\sigma-1}\).
Let \(g\) be the positive greatest common divisor of \(t\) and all the \(c_\sigma-1\).
Choose integers \(b_0,b_\sigma\) with \(g=b_0t+\sum_{\sigma\in\Gamma} b_\sigma(c_\sigma-1)\).
Then
\[
 z=r^{b_0}\prod_{\sigma\in\Gamma}
           (y^{c_\sigma-1}/z_\sigma)^{b_\sigma}\in K^\times,
          \qquad z^t=r^g,\qquad g\mid t .                            \tag{9}
\]
Every \(\sigma\) fixes \(\mu_g\), so \(\mu_g\subset K\).
By the [cyclotomic degree formula in Mil22, Lemma 5.9 and Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), \(\varphi(g)\le k\).
The prime power factors \(q^a\) of \(g\) contribute \(q^{a-2}(q-1)^2\) to \(\varphi(g)^2/g\).
Each contribution is at least one except for \(2^1\), which contributes \(1/2\).
Thus \(g\le2n^2\), including \(g=1\).
The argument covers \(t=1\) with \(g=1\) and \(z=r\).

<a id="precision"></a>
## A bound on the remaining exponent independent of the substitution

First, \(z\) in (9) is integral since substituting \(X^t\) into a monic integer polynomial annihilating \(r^g\) gives such a polynomial for \(z\).
All its conjugates have modulus greater than one by (9).
Thus \(k h(z)=\log|\mathrm N_{K/\mathbb Q}z|\ge\log2\), since the absolute norm is an integer greater than one.
Taking heights in (9) gives \(t h(z)=g h(r)\) by scaling each local logarithm.
Using \(|\sigma r|\le1+5C/4\) gives
\[
 \frac{\log2}{n}\le h(z)=\frac{g}{t}h(r),
 \qquad h(r)\le\log(1+5C/4)\le 2s\log p                              \tag{10}
\]
for large \(s\), since \(\ell\le n\).
In particular \(t\le 4n^3s\log p/\log 2\).
This preliminary estimate bounds the loss from the \(p\)-part of \(t\).

By transitivity on \(\mathcal O\) there is an automorphism of \(L\) taking \(\lambda\) to a member of \(J\).
Following it by the chosen embedding at \(p\) and restricting to \(K\) gives a prime of \(K\) with valuation \(v(p)=1\) satisfying
\[
                         v(r-1)=s .
\]
In this section \(v\) denotes the normalized valuation at that prime.
Write \(e,f_0\) for its ramification index and residue degree.
Then \(e f_0\le k\le n\), and (9) gives \(v(z)=0\).
The nonzero residue of \(z\) has \((p^{f_0}-1)\)-st power one.
Thus \(v(z^{p^{f_0}-1}-1)\ge1/e\).

For \(v(x-1)=w>0\), expansion of \(x^p=(1+(x-1))^p\) gives
\[
           v(x^p-1)\ge\min(1+w,pw).
\]
The term of degree one has valuation \(1+w\), every intermediate term has valuation at least \(1+2w\), and the last term has valuation \(pw\).
For \(w>1/(p-1)\) the linear term is uniquely minimal and equality holds with \(1+w\).
For \(w\ge1/e\) each step increases the valuation by at least \(1/e\).
Taking
\[
                        b=(p^{f_0}-1)p^n\le p^{2n}
\]
therefore gives \(v(z^b-1)\ge(n+1)/e>1/(p-1)\), also for \(p=2\).
Raising an element congruent to one to a positive power prime to \(p\) preserves the valuation of its difference from one, since the geometric sum reduces to that power.
Writing \(t=p^j t_0\) with \(p\nmid t_0\), the strict case of the expansion applied \(j\) times now yields
\[
 v(z^b-1)+j=v(z^{bt}-1)=v(r^{gb}-1)\ge s .
\]
All differences here are nonzero by the complex moduli in (9)–(10).
By (10), \(j\le\log t/\log p\le s/2\) for all sufficiently large \(s\) depending only on \(n,p\).

The height of \(1/(z^b-1)\) includes the contribution \(e f_0 v(z^b-1)\log p/k\) of this prime.
The triangle inequality at infinity and the finite ultrametric inequality give the opposite bound on \(h(z^b-1)\).
Together they give
\[
 \frac{s\log p}{2n}
 \le h\left(\frac1{z^b-1}\right)=h(z^b-1)
 \le \log2+b h(z)\le \log2+\frac{2b g s\log p}{t}.                   \tag{11}
\]
For \(s\log p\ge4n\log2\), (11) gives \(t\le8nbg\le B\).
All bounds used to choose the lower threshold on \(s\) are independent of \(N\).

<a id="poles"></a>
## An upper estimate for each retained contribution

Each zero of \(D_N\) has the form \(\xi=\alpha\eta\) with \(\eta^N=r_\lambda\).
For this particular zero we have
\[
 E_\alpha(\xi)\le
             \mathbb E_\sigma\log|1-(\sigma\eta)^{-1}| .
\]
Indeed replacing \(\max(1,|\sigma\xi|)\) in the denominator by \(|\sigma\xi|\) gives the right side.
We may now take the mean just over embeddings of \(K'(\eta)\) because the integrand depends only on \(\eta\).
For each embedding \(\sigma\) of \(K'\) the extensions \(\tau\) send \(\eta\) to one image times each member of \(\mu_{h_1}\) exactly once.
Factoring \(Z^{h_1}-1\) and using \(y=\eta^{h_1}\) gives
\[
           \prod_{\tau\mid\sigma}\bigl(1-(\tau\eta)^{-1}\bigr)
                           =1-(\sigma y)^{-1}.
\]
Since \(|\sigma y|=|\sigma r|^{1/t}\ge R^{1/t}\), this gives
\[
 E_\alpha(\xi)\le \frac1{h_1}\mathbb E_{\sigma:K'\hookrightarrow\mathbb C}
                   \log|1-(\sigma y)^{-1}|
          \le\frac{\log(1+R^{-1/t})}{h_1}
          \le\frac{B}{N}R^{-1/B}.                                    \tag{12}
\]
The average uses the conjugate images of one algebraic number.
It requires no other zero of \(D_N\) to remain a pole of \(f\).
Summing (12) over at most \(nN\) retained occurrences, including coincident roots from different \(\lambda\), proves (4) by (8).

<a id="circle"></a>
## Uniformity of the integral and the cost of the displayed pair

For any real \(\rho\ge0\), \(b_0>0\) and nonzero complex \(z\),
\[
 \int_{-\pi}^{\pi}\log^+\frac{b_0}{|\rho e^{i\theta}-z|}
                           \,\frac{d\theta}{2\pi}\le\frac{b_0}{|z|}.
                                                                    \tag{13}
\]
After rotation take \(z=|z|\).
For \(|\theta|\le\pi/2\) the distance is at least \(|z|\sin|\theta|\), by minimizing over \(\rho\), and for \(\pi/2\le|\theta|\le\pi\) it is at least \(|z|\).
Both bounds imply the lower bound \(|z||\theta|/\pi\).
For \(a_0=b_0/|z|\), the resulting integral \(\int_0^1\log^+(a_0/x)\,dx\) equals \(a_0\) if \(a_0\le1\) and \(1+\log a_0\le a_0\) otherwise.

Apply each embedding to \(U\) and all the \(r_\lambda\).
On the circle we use, suppressing the embedding,
\[
    \log^+|f_{1,N}|
       \le \log^+\frac{1}{\sqrt R\,|U-1|}
             +\sum_\lambda\log^+\frac{\sqrt R}{|U^N-r_\lambda|}.
\]
The product of the arguments of the logarithms on the right is \(R^{(n-1)/2}|f_{1,N}|\).
The angle of \(U^N\) is uniform by the change of variable on each of \(N\) equal arcs.
Its radius \(|\sigma\alpha|^{-N}\) is allowed in (13) without a size restriction.
Applying (13) first with \(z=1\) and then with \(z=\sigma r_\lambda\) proves (3).
It also gives \(I(1/(U-1))\le1\).

For every \(N\), (6), the unit leading coefficient at the finite primes and the root formula give
\[
 T(f_{a,N})=h(\alpha)+I(f_{a,N})
       +\mathbb E_\sigma\sum_{\lambda\in\mathcal O}
           \max\{-N\log|\sigma\alpha|,\log|\sigma r_\lambda|\}.       \tag{14}
\]
Indeed the \(N\) roots of the factor \(U^N-r_\lambda\) under \(\sigma\) have common modulus \(|\sigma\alpha||\sigma r_\lambda|^{1/N}\) and its leading coefficient has modulus \(|\sigma\alpha|^{-N}\).
The pair with constant numerator \(a\ne0\) is coprime.
Scaling both entries by \(1/M\) subtracts \(Y\) from the archimedean mean and adds \(Y\) to the normalized finite sum, since the finite maximum was one everywhere.

For \(N=1\) we have on the circle, at every embedding,
\[
    \frac{D_1^\sigma(X)}{M}
       =\prod_\lambda\left(1+\frac{X/(\sigma\alpha)-1}{\sigma u_\lambda}\right).
\]
The unit property gives \(|\sigma\alpha|^{-1}\le e^\mu\), since the negative and positive parts of the root logarithms both sum to \(\mu\).
Each added fraction has modulus at most \(4(1+e^\mu)/(3C)\).
For \(C\) large enough this is at most \(1/2\), so
\[
        \sup_{\sigma,\,|X|=1}
            \left|\log|D_1^\sigma(X)/M|\right|
                       \le \frac{8n(1+e^\mu)}{3C} .                   \tag{15}
\]
Here \(|\log|1+x||\le2|x|\) for \(|x|\le1/2\).
Consequently \(\mathcal M(D_1)=Y+O(n(1+e^\mu)/C)\).
For \(a=M-1\), the map \(x\mapsto\max(0,x)\) is Lipschitz with constant one, so (15) gives
\[
  \left|I(f_{M-1,1})-I\bigl(1/(U-1)\bigr)\right|
     \le |\log(1-1/M)|+\frac{8n(1+e^\mu)}{3C}.
\]
Together with (3), (6) and \(\Lambda(f_{a,1})=0\) this proves (5).

<a id="limits"></a>
## Choice on strict records and limits of the obstruction

If the unrestricted positive gap fails, [C933 v35, (9)](Yin_C_G0933_v35.md#records) supplies monic strict records with \(\mu\to0^+\) and \(d\to\infty\).
A strict record realizes the least positive logarithmic measure through its degree and the minimum through the preceding degree is strictly greater.
Eventually its roots are units and the polynomial is irreducible.
For the orbit maximizing the weight in [C1036 v3, (1)–(2)](Yin_C_G1036_v3.md#statement), positivity of that weight supplies at least one good prime with \(\ell>0\).
Here each first index in \(I_p\) gives exactly one member of \(J\).
These uses of the record and prime selection results retain their stated source and review scopes.

Fix the record, orbit and prime first.
Since \(C=p^{s\ell/n}\) grows without bound, the choice in (1) can enforce the threshold for (11), make \((n+1)R^{-1/2}\), \(nB R^{-1/B}\), \(n(1+e^\mu)/C\) and \(1/M\) as small as desired, and make \(Y\) as large as desired simultaneously.
For instance require each error to be at most \(1/d\) and \(Y\ge d\).
Then \(h(1/M)=h((M-1)/M)=Y\) grows faster than any fixed power of \(\log d\).
This selection gives no estimate at a prescribed precision.
The estimates (3) and (4) apply even when \(N\) is chosen after seeing all the values.
The comparable numerator estimate in (5) uses \(N=1\).

The denominator construction uses only the orbit values, so changing the representative as in [C1036 v6](Yin_C_G1036_v6.md#statement) while preserving that tuple leaves (4) unchanged.
For \(h(\beta)=o(Y)\) the joint cost of any allowed quotient is at least \((1-o(1))Y\).
This estimate concerns the specified auxiliary poles and their submultisets.
The [one point comparison for rational leading coefficients](Yin_C_G1028_v22.md#statement) allows other poles and carries its own external verification conditions.
Its asymmetric estimate plays no role in this proof.
A construction using different auxiliary poles remains open, as does the unrestricted Mahler measure problem.

## Assessment history

### Decision arbitrary-cancellation-among-the-specified-poles

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:56 |
| status | proved |
| reason | I accept (1) through (5) after R3408 and R3417. The orbit product gives the exact denominator at the original pole. The power extraction bound depends on the orbit size and the prime and is uniform in the substitution exponent. This controls the difference between the finite contribution and the available cost from every retained pole even after cancellation. The small circle integral in (3) therefore coexists with the large joint height in (4). The sharp examples in (5) have substitution exponent one. The argument does not cover arbitrary auxiliary pole locations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v7](#statement) | Small positive part on the circle, a uniform joint height lower bound for all allowed cancellations and two sharp examples at fixed input. |
| argument | [Orbit product](#values) | Integral correction and orders. |
| argument | [Heights](#places) | Finite contribution of the principal part. |
| argument | [Descent](#descent) | Extraction over cyclotomic fields. |
| argument | [Precision](#precision) | Uniform bound after substitution. |
| argument | [Poles](#poles) | Comparison at each retained pole. |
| argument | [Integrals](#circle) | Uniform integral bound and two asymptotics. |
| argument | [Records](#limits) | Selection and remaining restriction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Joint height conventions. |
| dependency | [C1036 v4](Yin_C_G1036_v4.md#statement) | Exact orbit orders. |
| dependency | [C1036 v4](Yin_C_G1036_v4.md#infinite) | Arbitrarily large common precisions. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Galois orbit product. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Local absolute values. |
| dependency | [C904 v275](Yin_C_G0904_v275.md#layers) | Local degree. |
| dependency | [C904 v330](Yin_C_G0904_v330.md#residues) | Specialization at a unit. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#descent) | Commuting automorphisms. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree of a cyclotomic extension. |
| dependency | [C1036 v3](Yin_C_G1036_v3.md#statement) | Positive orbit weight. |
| support | [C1036 v6](Yin_C_G1036_v6.md#statement) | Comparison with changes in the evaluation kernel. |
| support | [C1028 v22](Yin_C_G1028_v22.md#statement) | A distinct comparison for rational leading coefficients. |
| review | [R3408](../audits/reviews/Yin_R_G3408_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3417](../audits/reviews/Yin_R_G3417_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-cancellation-among-the-specified-poles)
