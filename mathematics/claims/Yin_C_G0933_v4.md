---
author: Yin
---

# Common ideal divisors of powers of two conjugate units

<a id="statement"></a>
## Uniform estimates and the exceptional products

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), with monic minimal polynomial \(P\), and assume
\[
 [\mathbb Q(\alpha^j):\mathbb Q]=d\quad(j\ge1),\qquad
 0<\mu=\log M(P)=dh\le1,\qquad h=h(\alpha).
\]
Here \(h(\cdot)\) is the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), and all logarithms are natural.
Write \(\mu_\infty\) for the group of all roots of unity.
For any number field \(E\) of degree \(D\), use [integer prime ideal valuations and absolute ideal norms](../audits/literature/BGH21/Yin_U001.md#normalization) in its ring of integers.
For a nonzero algebraic integer \(z\) in \(E\) and units \(x,y\ne1\) in \(E\), put
\[
 \begin{aligned}
 L_E(z)&=\frac{\log|N_{E/\mathbb Q}z|}{D}
       =\frac1D\sum_{\mathfrak P}v_{\mathfrak P}(z)\log\mathrm N\mathfrak P,\\
 G_E(x,y)&=\frac1D\log\mathrm N\big((1-x,1-y)\mathcal O_E\big)\\
       &=\frac1D\sum_{\mathfrak P}
           \min\{v_{\mathfrak P}(1-x),v_{\mathfrak P}(1-y)\}
                  \log\mathrm N\mathfrak P .
 \end{aligned}
\]
The sums run over nonzero prime ideals.
We omit \(E\) on extending the field, as justified [below](#weights).

Fix \(\kappa>0\), put \(\rho=\kappa/(1+\kappa)\), and let positive integers \(N,q,k\) satisfy
\[
        N\ge d^{1+\kappa},\qquad q\mid N,\qquad
        q\le N^{\rho/8},\qquad k=N/q .
\]
Let \(\beta\ne\alpha\) be any conjugate of \(\alpha\), and let \(\xi,\eta\) be arbitrary \(q\)-th roots of unity.
Set \(X=\xi^{-1}\alpha^k,\ Y=\eta^{-1}\beta^k\).
As \(N\to\infty\), uniformly over all these choices,
\[
 \boxed{\quad L(1-X)\sim kh,\qquad
          G(X,Y)=o_\kappa(kh)\quad\text{if }\alpha\beta\notin\mu_\infty .\quad} \tag{1}
\]
The first estimate holds for \(\alpha\) alone.
If \(\alpha\beta=\zeta\in\mu_\infty\), then
\[
 G(X,Y)=L(1-X)\quad\text{when }\zeta^k=\xi\eta,\qquad
 G(X,Y)\le\log 2\quad\text{otherwise}.                              \tag{2}
\]
In particular, at \(q=1\) the common log weight is \(o_\kappa(Nh)\) outside the case \((\alpha\beta)^N=1\).
The proposed exclusion \(\beta\ne\alpha^{\pm1}\) alone fails even as \(d\to\infty\).
The [family below](#counterexample) has \(\beta=-\alpha^{-1}\), so every even \(N\) gives the full weight.

<a id="application"></a>
## How much weight can have large local degree

Let \(K=\mathbb Q(\alpha)\) and let \(w\) count the conjugates \(\beta\) with \(\beta/\alpha\in\mu_\infty\) or \(\alpha\beta\in\mu_\infty\), including \(\alpha\).
Then \(1\le w\le2\).
For a nonzero prime \(\mathfrak p\) of \(\mathcal O_K\) above \(p\), write \(e_{\mathfrak p},f_{\mathfrak p}\) for its ramification index and residue degree, \(a_{\mathfrak p}=v_{\mathfrak p}(1-\alpha^N)\), and \(o_{\mathfrak p}\) for the multiplicative order of \(\alpha\bmod\mathfrak p\).
Put \(t_+=\max(t,0)\).
Uniformly in the same range as \(N\to\infty\),
\[
 \frac1d\sum_{\mathfrak p}
       (e_{\mathfrak p}f_{\mathfrak p}-w)_+ a_{\mathfrak p}\log\mathrm N\mathfrak p
                         =o_\kappa(dNh).                              \tag{3}
\]
At \(o_{\mathfrak p}=N\) put \(r_q(p)=\operatorname{ord}_{q}(p)\), with \(r_1(p)=1\).
Then
\[
 \frac1d\sum_{o_{\mathfrak p}=N}
      \left(\frac{e_{\mathfrak p}f_{\mathfrak p}}{r_q(p)}-w\right)_+
                   a_{\mathfrak p}\log\mathrm N\mathfrak p
                        =o_\kappa\big(d\varphi(q)kh\big).              \tag{4}
\]
Here \(\varphi\) is Euler's totient.

In particular, let \(d\to\infty\) and fix \(\lambda>0\).
The ideals with \(f_{\mathfrak p}\ge\lambda d\) contribute \(o_{\kappa,\lambda}(Nh)\) to the total normalized weight \(\sim Nh\).
Their primitive part contributes \(o(\varphi(N)h)\) whenever \(N/\varphi(N)\) stays bounded.
At arbitrary indices in the stated range, set
\[
              q_*=\prod_{\substack{\ell\mid N,\ \ell\ {\rm prime}\\
                                   \ell\le(\rho/32)\log N}}\ell .
\]
For every fixed \(B\ge1\) the primitive ideals with \(f_{\mathfrak p}\ge\lambda d\) and \(r_{q_*}(p)\le B\) contribute \(o(\varphi(N)h)\).
All these weights include the full multiplicity \(a_{\mathfrak p}\).

<a id="inputs"></a>
## Origin and scope of the proof

This proof draft is a project deduction for Sheng Yin on 2026-12-15T07:10 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed applying the [four-term comparison of C917 v186](Yin_C_G0917_v186.md#intersection) to actual small units and combining Galois averaging with the [small twists of C933 v2](Yin_C_G0933_v2.md#twists).
I developed the counterexample, the modified argument and the local degree estimates as the delegated researcher.
I adapt the [edge coordinates](Yin_C_G0917_v186.md#coordinates), [interpolation](Yin_C_G0917_v186.md#interpolation) and [triple argument](Yin_C_G0917_v186.md#triple) of C917 v186, giving the argument here for the varying unit fields.
The [earlier conditional result](Yin_C_G0917_v186.md#statement) concerns totally real grid values.
Here a degree estimate for a monomial on a fixed binomial replaces the totally real height floor, and an exact field norm replaces positivity at the embeddings.
For comparison, [Corvaja and Zannier, CZ05, Proposition 2, p. 7](../audits/literature/CZ05/Yin_U001.md#s-unit-gcd) fixes the field and the set of places.
Its exceptional pairs give no uniform threshold for these fields.

<a id="weights"></a>
## Heights, extension of ideals and the external inequality

For \(E'/E\) and \(\mathfrak P'\mid\mathfrak P\), the valuation of an element of \(E^\times\) is multiplied by \(e(\mathfrak P'/\mathfrak P)\), and the log norm of the prime by \(f(\mathfrak P'/\mathfrak P)\).
The same multiplier \(e\) acts on the minimum of two valuations.
Since \(\sum_{\mathfrak P'\mid\mathfrak P}ef=[E':E]\), division by the field degree preserves both \(L\) and \(G\), also for sums restricted to all primes above a specified set.
These are the [degree formula, Stacks Project, Tag 09E8](../audits/literature/The26b/Yin_U001.md#the26b-u001) and the [ideal norm formulas, Sutherland, Sut21c, Lecture 6, pp. 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11](../literature/pdf/Sut21c.pdf#page=4), applied to rings of integers.
We use these standard inputs at statement scope.

For nonzero coordinates \(a_i\in E\) write
\[
 \begin{aligned}
 h([a])&=\frac1D\left(\sum_{\sigma:E\hookrightarrow\mathbb C}
                 \log\max_i|\sigma(a_i)|
           -\sum_{\mathfrak P}\min_i v_{\mathfrak P}(a_i)\log\mathrm N\mathfrak P\right),\\
 \operatorname{rad}_E(a)&=\frac1D\sum_{\mathfrak P:\ v_{\mathfrak P}(a_i)
                    \ \mathrm{not\ all\ equal}}\log\mathrm N\mathfrak P .
 \end{aligned}
\]
We count both embeddings of a complex pair and use \(h(z)=h([z:1])\).
For heights we can omit zero coordinates, with \(h(0)=0\).
The product formula gives \(h(z^{-1})=h(z)\) for \(z\ne0\) and
\[
 \frac1D\sum_{\mathfrak P}(v_{\mathfrak P}(z))_+\log\mathrm N\mathfrak P
                 \le h(z).
\]
The latter follows by keeping the finite terms of \(h(z^{-1})\).
We use the usual product and power inequalities from the same formulas, as in [Pineda Montoya, PM26b, Lemma 2.1, pp. 8–9](../literature/pdf/PM26b.pdf#page=8).

The external theorem used here is [OpenAI, Ope26u, family 383, relative Theorem B, equal-field specialization (1)](../audits/literature/Ope26u/Yin_U001.md#equal-field), with the [normalization (2)](../audits/literature/Ope26u/Yin_U001.md#normalization) and [external acceptance and inspection limits](../audits/literature/Ope26u/Yin_U001.md#evidence) of that source unit.
For \(r=2,3\) and fixed \(\varepsilon>0\) there is a nonzero homogeneous \(\Pi_r\in\mathbb Q[Z_1,\ldots,Z_r]\), with \(\Pi_2=1\).
For every \(u>0\) there is a constant \(C_{r,\varepsilon,u}\) independent of \(E\) such that
\[
 h([a])\le(1+\varepsilon)\operatorname{rad}_E(a)
       +C_{r,\varepsilon,u} D^u(1+\delta_E),\qquad
 \delta_E=D^{-1}\log|\operatorname{disc}E|,                            \tag{5}
\]
for every zero sum of \(r+1\) nonzero entries with \(\Pi_r(a_1,\ldots,a_r)\ne0\).
In each application both fields in the theorem are \(E\), the relative degree bound is one and the relative ramification term vanishes.
I rely on the accepted mathematical statement, without examining code or independently checking its full proof.
No effectiveness in \(\varepsilon\) is assumed.

<a id="counterexample"></a>
## Noninverse conjugates giving equal ideals

For even \(n\ge2\) take
\[
 F_n(T)=T^{2n}-T^{n+1}-T^{n-1}-1,\qquad
 T^{2n}F_n(-1/T)=-F_n(T).
\]
The [circle integral for Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and the arithmetic-geometric mean inequality give
\[
 M(F_n)^2\le\int_0^1 |F_n(e^{2\pi i t})|^2\,dt=4,
\]
by orthogonality of the four distinct exponents.
Every root is a unit.
At a root \(z\) one has \(z^n-z^{-n}=z+z^{-1}\).
On the unit circle the two sides are purely imaginary and real, respectively, and hence both vanish.
This gives exactly \(\pm i\), which do satisfy the equation since \(n\) is even.
Since \(F'_n(i)=-2ni-2(-1)^{n/2}\), these roots are simple and
\[
 H_n=F_n/(T^2+1)\in\mathbb Z[T],\qquad |H_n(i)|^2=1+n^2 .
\]

An irreducible monic factor \(A\) of \(H_n\) has \(A(0)=\pm1\).
The involution \(z\mapsto-1/z\) takes it to the monic irreducible factor \(A(0)^{-1}T^{\deg A}A(-1/T)\) with the same multiplicity.
At \(i\) the two values have the same modulus.
If all factors belonged to distinct pairs, \(|H_n(i)|^2\) would be a square of an integer, since \(|A(i)|^2\) is integral.
But \(n^2<1+n^2<(n+1)^2\), so there is an invariant factor.

A root \(z\) of \(F_n\) whose inverse is also a root satisfies \(z^n-z^{-n}=z^{-n}-z^n=z+z^{-1}\), forcing \(z=\pm i\).
Thus all factors of \(H_n\) are nonreciprocal.
By [Smyth, Smy71, main theorem, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), each has measure at least the real root \(\theta>1\) of \(T^3-T-1\).
This use is for nonzero algebraic integers different from one, at the [inspected scope of the published proof](../audits/literature/Smy71/Yin_U001.md#smy71-u001).
As \(\theta^3=\theta+1>2\) and \(M(H_n)=M(F_n)\le2\), at most two irreducible factors occur with multiplicity.
A distinct pair together with the invariant factor would require three.
Consequently every irreducible factor is invariant.

Choose a positive root \(\alpha_n>1\), which exists since \(F_n(1)<0\) and \(F_n(T)\to+\infty\) as \(T\to+\infty\).
For a root \(z\) of modulus \(r=\alpha_n\),
\[
 r^n-r^{-n}\le |z^n-z^{-n}|=|z+z^{-1}|\le r+r^{-1}=r^n-r^{-n}.
\]
Equality in the upper triangle inequality forces \(z=\pm r\), and \(-r\) fails the equation since \(n\) is even.
If two distinct conjugates of \(\alpha_n\) had torsion quotient, sending the first to \(\alpha_n\) by a Galois automorphism would give another root of this modulus.
All positive powers therefore preserve degree, since the conjugates of each power are exactly the powers of the conjugates.
The invariance of its factor gives the conjugate \(\beta_n=-\alpha_n^{-1}\ne\alpha_n^{\pm1}\).

We have \(\theta\le M(\alpha_n)\le2\), where \(M(\alpha_n)\) denotes the measure of its minimum.
In particular \(\alpha_n\le2\), so \(\alpha_n^n=\alpha_n+\alpha_n^{-1}+\alpha_n^{-n}\le4\) and \(\alpha_n\to1\).
Bounded degree and measure would bound every integer coefficient by the corresponding binomial coefficient times two.
Finiteness in each bounded degree range now gives \(d_n=[\mathbb Q(\alpha_n):\mathbb Q]\to\infty\).
For every even \(N\) the identity \(1-\beta_n^N=-\alpha_n^{-N}(1-\alpha_n^N)\) gives equal ideals.
Even without (5), for each fixed \(n\) all conjugates avoid the unit circle, so
\[
 \frac{L(1-\alpha_n^N)}{N}
   =\frac1{d_n}\sum_\sigma\frac{\log|1-\sigma(\alpha_n)^N|}{N}
                      \longrightarrow h(\alpha_n).
\]
Each summand before averaging tends to \(\log\max(1,|\sigma(\alpha_n)|)\).
Choosing an even \(N_n\ge d_n^{1+\kappa}\) with relative error at most \(1/n\) gives a sequence with \(G(\alpha_n^{N_n},\beta_n^{N_n})/(N_nh(\alpha_n))\to1\).
This contradicts the proposed uniform estimate with only the two literal exclusions.
The same family has \(\mu_n=\log M(\alpha_n)\ge\log\theta\) throughout.

<a id="cost"></a>
## Power height and discriminant in the two-generator field

The degree \(d\) is at least two because the rational units are torsion.
By [Voutier, Vou96, Corollary 2, author manuscript p. 4](../audits/literature/Vou96/Yin_U001.md#height), used at its accepted statement scope, we have
\[
 dh>\frac{2}{\log^3(3d)},\qquad d\le N^{1-\rho},\qquad
 H:=kh=h(X)=h(Y)\ge N^{7\rho/8-o(1)}.                               \tag{6}
\]
Indeed \(k\ge N^{1-\rho/8}\), and multiplying by a root of unity preserves height at every place.

For any fixed number field \(F\) let \(E=F(\alpha,\beta,\zeta_q)\), where \(\zeta_q\) has order \(q\).
We can omit \(\beta\) when only \(X\) is needed.
Then
\[
 D=[E:\mathbb Q]\le [F:\mathbb Q]d^2q,\qquad
 \delta_E\le\log D+4(d-1)h+O_F(1).                                  \tag{7}
\]
To see this, take the products of members of a fixed integral basis of \(F\) with \(\alpha^i\beta^j\zeta_q^\ell\), \(0\le i,j<d,\ 0\le\ell<q\).
These integral elements span \(E\) over \(\mathbb Q\) by successive adjunction, so choose \(D\) of them forming a basis.
The square of the absolute determinant of their embedding matrix is \(|\operatorname{disc}E|\) times the square of their lattice index in \(\mathcal O_E\), by change of integral basis.
The row at \(\sigma\) has Euclidean norm at most
\[
 C_F\sqrt D\,\max(1,|\sigma\alpha|)^{d-1}
                   \max(1,|\sigma\beta|)^{d-1},
\]
where \(C_F\) bounds all absolute conjugates of the fixed basis members.
Multiplying row bounds, taking twice the logarithm and dividing by \(D\) gives (7), with each conjugate occurring equally often.
This is the determinant argument of [Mahler, Mah64, Lemma 1 and (3), pp. 257–258](../literature/pdf/Mah64--reprint.pdf#page=2) applied to the transpose, as in [C933 v2, (7)](Yin_C_G0933_v2.md#twists).
It requires no disjointness of fields.

Since \(\mu\le1\), choosing \(u=\rho/8\) in (5) gives
\[
 D^u(1+\delta_E)\ll_F N^{(2+\rho/8)\rho/8}(1+\log N)=o_\kappa(H)      \tag{8}
\]
for each fixed \(F\).
No estimate in the normal closure will require (5).
Applying (5) in \(\mathbb Q(\alpha,\zeta_q)\) to the triple \((X,-1,1-X)\) gives
\[
 H\le(1+\varepsilon)L(1-X)+o_{\varepsilon,\kappa}(H),\qquad
 L(1-X)\le H+\log2 .
\]
Indeed the height dominates \(h(X)\), the radical charges only divisors of \(1-X\), and \(|1-z|\le2\max(1,|z|)\) at each embedding.
Taking the limit first for fixed \(\varepsilon\), then letting it decrease to zero, proves the first assertion of (1).
For (2), \(XY=\zeta^k/(\xi\eta)\) is torsion.
If it equals one then \(1-Y=-X^{-1}(1-X)\).
Otherwise \(1-XY=(1-X)+X(1-Y)\) gives \(G(X,Y)\le L(1-XY)\le\log2\).

<a id="binomials"></a>
## Multiplicative dependence and the degree of a fixed monomial value

The power hypothesis rules out a torsion quotient of distinct conjugates.
There can be at most one \(\beta\) with \(\alpha\beta\in\mu_\infty\), since two such conjugates would have torsion quotient.
If \(\alpha^r\beta^s\) is torsion for integers \(r,s\) not both zero, comparing the heights of \(\alpha^r\) and \(\beta^{-s}\) gives \(|r|=|s|>0\).
Thus the \(w\) conjugates counted [above](#application) are precisely those multiplicatively dependent with \(\alpha\), as in [C345 v264, multiplicative labels](Yin_C_G0345_v264.md#labels).
For a reciprocal \(P\) the unique product partner is \(\alpha^{-1}\).
By Smyth's bound this applies in particular when \(\mu<\log\theta\).

In the rest of the proof of (1) assume \(\beta\ne\alpha\) and \(\alpha\beta\notin\mu_\infty\).
For every fixed \((r,s)\in\mathbb Z^2\setminus\{(0,0)\}\) and \(c\in\overline{\mathbb Q}^{\,\times}\), the equation
\[
                         X^rY^s=c                                   \tag{9}
\]
is impossible uniformly for large \(N\).
Indeed \(\gamma=\alpha^r\beta^s\) is a nontorsion unit and (9) gives
\[
                   \gamma^N=c^q,\qquad kh(\gamma)=h(c).
\]
If \(s\ne0\), then \(\beta^{sN}=c^q\alpha^{-rN}\in\mathbb Q(\alpha,c)\).
The inclusion \(\mathbb Q(\beta^{sN})\subseteq\mathbb Q(\beta)\) is an equality by the power hypothesis and invariance under inversion.
Hence \([\mathbb Q(\gamma):\mathbb Q]\le d[\mathbb Q(c):\mathbb Q]\), also immediate if \(s=0\).
A nontorsion unit has degree at least two, so Voutier's same corollary gives
\[
             h(c)\gg_c \frac{k}{d\log^3(3d)}\longrightarrow\infty .
\]
This contradicts the fixed choice of \(c\).
Without (9), the compositum estimate alone gives only \([\mathbb Q(\gamma):\mathbb Q]\le d^2\).

<a id="curves"></a>
## Excluding every fixed curve in the torus

We show that for every fixed nonzero Laurent polynomial \(Q\) in two variables over \(\overline{\mathbb Q}\), one has \(Q(X,Y)\ne0\) uniformly for sufficiently large \(N\).
Factor over \(\overline{\mathbb Q}\) and omit monomials, which never vanish.
If a factor has collinear exponents, remove a monomial and use the primitive integral direction of the line.
The resulting univariate polynomial in a monomial can vanish only at finitely many fixed nonzero values, already excluded by (9).

For an irreducible factor with a two-dimensional Newton polygon, choose a primitive direction of one edge and complete it to an integral basis of \(\mathbb Z^2\).
Orient the second basis vector so that the second coordinates of the exponents are minimal on that edge.
The two basis vectors define Laurent monomials \(U,V\) in the original coordinates, with inverse Laurent monomials since the determinant is \(\pm1\).
Translate the exponents by a monomial so that their minima in each new coordinate are zero.
The equation now has the form
\[
 f(U,V)=\sum_{j=0}^s f_j(U)V^j=0,\quad
 s\ge1,\quad f_s\ne0,\quad f_j\in\overline{\mathbb Q}[U].
\]
The edge supplies at least two terms of \(f_0\), so \(f_0\) has a nonzero root \(c\).
The polynomial \(f(c,V)\) is nonzero, since otherwise \(U-c\) would divide the irreducible Laurent polynomial \(f\) of positive width in \(V\).
Fix a number field \(F\) containing \(c\) and all the coefficients.

Let \(x=U(X,Y)\), \(y=V(X,Y)\) and suppose \(f(x,y)=0\).
By (9) we may assume \(x\ne c\) and \(f_s(x)\ne0\).
Writing \(m=\max_{f_j\ne0}\deg f_j\), we have
\[
 h(y)\le m h(x)+O_f(1),\qquad 2H\ll_f h(x)+1.                         \tag{10}
\]
In fact, at a place with \(|y|>1\), divide the root equation by \(y^{s-1}f_s(x)\).
This bounds \(|y|\) by \(\max_j |f_j(x)|/|f_s(x)|\) at finite places and by \(s\) times that ratio at infinity.
The ratio is at least one.
The product formula gives \(h(y)\le h([f_0(x):\cdots:f_s(x)])+\log s\).
Evaluating the fixed polynomials at each place bounds the latter projective height by \(m h(x)+O_f(1)\), using the maximum coefficient norm and a factor \(m+1\) at infinity.
The inverse monomials give the second bound of (10).
Constants indexed by \(f\) may depend on the fixed edge, basis and \(c\).

<a id="fiber"></a>
## Interpolation and the radical on the fiber

In \(\mathcal A=F[U^{\pm1},V^{\pm1}]\) we have for any integer \(l\ge1\)
\[
 \dim_F\mathcal A/(f,(U-c)^l)\le l(s-1).                              \tag{11}
\]
At \(l=1\) the quotient is \(F[V^{\pm1}]/(f(c,V))\).
Remove the largest power of \(V\) from \(f(c,V)\), which has zero constant term.
The remaining polynomial has nonzero constant term and degree at most \(s-1\).
Its ordinary quotient already has \(V\) invertible, with zero quotient in the constant case.
For general \(l\), filter by the powers of \(U-c\).
Multiplication by \((U-c)^i\) maps the quotient at \(l=1\) onto the \(i\)-th successive quotient for \(0\le i<l\).
This gives (11) also for \(s=1\).

Choose integers \(a>(s-1)m\) and \(b\ge1\) with \(b+s>(s-1)a\), and set \(l=b+a\).
Then \(s(b+1)>(s-1)l\) and
\[
                         \nu=\frac{b+(s-1)m}{l}<1 .
\]
By (11) a nonzero linear combination \(R\) of the monomials \(U^iV^j\), \(0\le i\le b,\ 0\le j<s\), satisfies
\[
             R=R_1f+R_2(U-c)^l,\qquad R_1,R_2\in\mathcal A.            \tag{12}
\]
Fix such a choice.
The polynomial \(f\) is irreducible in \(F(U)[V]\).
Indeed it is prime in the factorial Laurent ring, and its positive width in \(V\) prevents it from dividing a nonzero polynomial in \(U\) alone, since widths add.
It remains prime after localizing at those polynomials, and \(f_0\ne0\) rules out a factor \(V\).
As \(\deg_V R<s\), the Euclidean algorithm in \(F(U)[V]\) followed by clearing denominators puts a nonzero polynomial in \(F[U]\) in the ideal \((f,R)\) of \(F[U,V]\).
Its finitely many nonzero roots are excluded for \(x\) by (9), so \(R(x,y)\ne0\).

Work in \(E=F(\alpha,\beta,\zeta_q)\) from (7).
Omit the primes where \(c\) is a nonunit or a coefficient of \(R_2\) is nonintegral.
Their normalized weight is \(O_f(1)\) since they lie above a fixed finite set in \(F\), and the sum of relative residue degrees above any prime is at most \([E:F]\).
Elsewhere \(x,y\) are units and \(R_2(x,y)\) is integral.
At any remaining prime dividing \(x-c\), (12) gives
\[
             v_{\mathfrak P}(R(x,y))\ge l\,v_{\mathfrak P}(x-c).
\]
The triple \((x,c-x,-c)\) has nonzero entries, and away from the omitted primes its radical counts exactly the primes dividing \(x-c\).
The positive valuation bound, the bidegree of \(R\) and (10) imply
\[
 \begin{aligned}
 \operatorname{rad}_E(x,c-x,-c)
 &\le l^{-1}h(R(x,y))+O_f(1)\\
 &\le l^{-1}\big(bh(x)+(s-1)h(y)\big)+O_f(1)
 \le \nu h(x)+O_f(1).
 \end{aligned}
\]
The middle bound follows by estimating each monomial at each place, as for (10).
Keeping the first and last coordinates bounds the triple height below by \(h(x/c)\ge h(x)-h(c)\).
Take fixed \(\varepsilon'>0\) with \((1+\varepsilon')\nu<1\).
Equations (5) and (8) yield
\[
           [1-(1+\varepsilon')\nu]h(x)\le O_f(1)+o_{f,\kappa}(H),
\]
contradicting (6) and (10).
There are only finitely many factors to exclude for the prescribed \(Q\).

<a id="four-terms"></a>
## The exact norm at infinity in the four-term inequality

Use the zero sum of nonzero entries
\[
 \mathbf a=\big(X(1-Y),\;-(1-Y),\;-Y(1-X),\;1-X\big).
\]
For fixed \(\varepsilon>0\), the pullback of \(\Pi_3\) in (5) on its first three entries is a nonzero polynomial.
Indeed, for a projective triple \([a_1:a_2:a_3]\) put \(a_4=-a_1-a_2-a_3\).
On the nonempty open set where \(a_1a_2a_3a_4(a_1+a_2)\ne0\), substituting \(X=-a_1/a_2,\ Y=-a_3/a_4\) gives \((a_1,a_2,a_3,a_4)\) multiplied by the nonzero factor \((a_1+a_2)/(a_2a_4)\).
A zero pullback would make the homogeneous polynomial vanish on this open set.
By [fixed-curve exclusion](#curves) the pullback is nonzero at the actual point for all sufficiently large \(N\), with a threshold allowed to depend on \(\varepsilon,\kappa\).

Take \(E=\mathbb Q(\alpha,\beta,\zeta_q)\), \(G=G_E(X,Y)\), \(L_X=L_E(1-X)\) and \(L_Y=L_E(1-Y)\).
At a prime put \(s=v_{\mathfrak P}(1-X)\), \(t=v_{\mathfrak P}(1-Y)\).
The four orders are \(t,t,s,s\), giving a loss \(\min(s,t)\) in the height and a radical indicator
\[
              \mathbf1_{s\ne t}\le |s-t|=s+t-2\min(s,t).
\]
At each embedding the maximum over the last two entries is \(|1-\sigma X|\max(1,|\sigma Y|)\).
Retaining the logarithm of the first factor with its sign gives
\[
 h([\mathbf a])\ge L_X+H-G,\qquad
 \operatorname{rad}_E(\mathbf a)\le L_X+L_Y-2G .
\]
Thus (5) and (8) give
\[
 \begin{aligned}
 (1+2\varepsilon)G
 &\le \varepsilon L_X+(1+\varepsilon)L_Y-H+o_{\varepsilon,\kappa}(H)\\
 &\le 2\varepsilon H+(1+2\varepsilon)\log2+o_{\varepsilon,\kappa}(H).
 \end{aligned}
\]
The exact \(L_X\) in both bounds avoids any pointwise lower bound for \(|1-\sigma X|\).
After division by \(H\), the uniform upper limit is at most \(2\varepsilon/(1+2\varepsilon)\) for every fixed \(\varepsilon>0\).
This proves (1).

<a id="orbits"></a>
## Averaging the valuation over decomposition orbits

Let \(L\) be the splitting field of \(P\) with \(\zeta_q\) adjoined.
For a prime \(\mathfrak P\) of \(L\) above \(\mathfrak p\) of \(K\), let \(D_{\mathfrak P}\) be its decomposition group over \(\mathbb Q\).
We use the [decomposition group and residue map, Stacks Project, Tags 09EC and 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001) at their accepted scope, including ramified primes.
In a Galois extension the primes over a given prime form one orbit.
Indeed, if there were two orbits, the Chinese remainder theorem would give an integer of the upper field reducing to zero throughout one orbit and to one throughout the other.
Its norm to the lower field would reduce to both zero and one at the prime below.
Thus the stabilizer has order the product of the relative ramification index and residue degree by the degree formula.
The stabilizer of \(\alpha\) in \(D_{\mathfrak P}\) is the decomposition group over \(K\).
Taking the ratio of the two orders and using the tower laws gives
\[
             |D_{\mathfrak P}\alpha|=e_{\mathfrak p}f_{\mathfrak p}.
\]
This counts conjugates even if their residues coincide.
For every \(\beta\) in that orbit,
\[
 v_{\mathfrak P}(1-\beta^N)=v_{\mathfrak P}(1-\alpha^N)
                          =e(\mathfrak P/\mathfrak p)a_{\mathfrak p}. \tag{13}
\]

At most \(w\) orbit members are multiplicatively dependent with \(\alpha\).
Sum the common valuations at \(\mathfrak P\) for the \(d-w\) independent conjugates, counting at least \((e_{\mathfrak p}f_{\mathfrak p}-w)_+\) copies of (13).
Multiply by \(\log\mathrm N\mathfrak P/[L:\mathbb Q]\) and sum over all primes of \(L\).
The [extension formula](#weights) gives
\[
 \frac1d\sum_{\mathfrak p}(e_{\mathfrak p}f_{\mathfrak p}-w)_+
                 a_{\mathfrak p}\log\mathrm N\mathfrak p
 \le \sum_{\beta\ {\rm independent\ of}\ \alpha} G_L(\alpha^N,\beta^N).
\]
Each summand on the right can be evaluated in \(\mathbb Q(\alpha,\beta)\) and is uniformly \(o_\kappa(Nh)\) by (1) at \(q=1\).
This gives (3).
At \(f_{\mathfrak p}\ge\lambda d\) the positive part is at least \(\lambda d-2\), which gives the claimed proportion as \(d\to\infty\).

<a id="diagonal"></a>
## Primitive ideals and equal twists

If \(o_{\mathfrak p}=N\), then \(N\mid p^{f_{\mathfrak p}}-1\).
In particular \(p\nmid N\), and \(\alpha^k\bmod\mathfrak P\) has order \(q\).
The \(q\)-th roots of unity reduce distinctly because \(T^q-1\) is separable in this characteristic.
There is a unique primitive \(q\)-th root \(\xi\) in \(L\) reducing to \(\alpha^k\bmod\mathfrak P\).
In the product \(1-\alpha^N=\prod_{\zeta^q=1}(1-\zeta^{-1}\alpha^k)\) every other factor is a unit at \(\mathfrak P\).
Thus the valuation of \(1-\xi^{-1}\alpha^k\) is the full value in (13).

The map \(\beta\mapsto\beta^k\bmod\mathfrak P\) on \(D_{\mathfrak P}\alpha\) is equivariant for the action on the residue field.
Its image is the full orbit of \(\alpha^k\bmod\mathfrak P\) under \(p\)-th powering by surjectivity of the residue map.
This orbit has size \(r_q(p)\), and transitivity makes all fibers equal in size.
Exactly \(e_{\mathfrak p}f_{\mathfrak p}/r_q(p)\) conjugates in the decomposition orbit give the same residue as \(\alpha^k\).
For each of them \(1-\xi^{-1}\beta^k\) also has the full valuation (13), by the same factorization and uniqueness.
After excluding at most \(w\) members and summing as above, the left side of (4) is at most
\[
 \sum_{\beta\ {\rm independent\ of}\ \alpha}
 \ \sum_{\operatorname{ord}(\xi)=q}
              G_L(\xi^{-1}\alpha^k,\xi^{-1}\beta^k).
\]
There are only \((d-w)\varphi(q)\) terms and (1) is uniform for each, proving (4).

By [C933 v2, (1)](Yin_C_G0933_v2.md#statement) and its [exact-order argument](Yin_C_G0933_v2.md#simple),
\[
 \frac1d\sum_{o_{\mathfrak p}=N} a_{\mathfrak p}\log\mathrm N\mathfrak p
                             \sim\varphi(N)h.                         \tag{14}
\]
Indeed at such a prime only \(\Phi_N(\alpha)\) contributes in the cyclotomic factorization.
Thus the sum lies between the weight \(S_N(\alpha)\) of the simple primitive ideals and \(L_K(\Phi_N(\alpha))\), both covered there for the present units and range.
That argument uses the triple case of (5).
When \(N/\varphi(N)\) is bounded, (3) already gives the asserted primitive proportion.
For general \(N\), [C933 v2, (6)](Yin_C_G0933_v2.md#twists) gives \(q_*\le N^{\rho/8}\) and \((N/q_*)\varphi(q_*)\sim\varphi(N)\).
With \(q=q_*\), \(f_{\mathfrak p}\ge\lambda d\) and \(r_q(p)\le B\), the positive part in (4) is at least \(\lambda d/B-2\).
This proves the remaining assertion.

<a id="limits"></a>
## The second twist and the remaining question

Summing over all ordered pairs of primitive twists, including equal twists, would count every independent member of the decomposition orbit at its corresponding pair.
The resulting sum has \((d-w)\varphi(q)^2\) terms, each bounded by \(o_\kappa(kh)\).
For \(q=q_*\) the resulting bound after division by \(d\) is \(o_\kappa(\varphi(q_*)^2kh)\), whereas (14) has scale \(\varphi(q_*)kh\).
We have no rate absorbing the additional factor \(\varphi(q_*)\) when it grows.
Consequently this argument leaves open the unrestricted primitive proportion at \(N\ge d^{1+\kappa}\).

We have used the full minimum, its actual conjugates and the ideals of the maximal orders.
The [deficient linear observations in C910 v16](Yin_C_G0910_v16.md#observations) do not replace these data, and no reconstruction from a scalar weight is claimed.
The failure of the proposed pair estimate occurs at measure bounded away from zero.
Neither it nor the corrected estimate decides the unrestricted Lehmer problem.

## Assessment history

### Decision common-powers-of-conjugates

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:25 |
| status | proved |
| reason | The example requires exclusion of torsion products even for power-preserving inputs. The fixed-curve argument and valuation comparison give uniform bounds for the corrected statement, with the indicated limits on primitive twisting. The proof uses Ope26u at the accepted external scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree and height hypotheses, both free twists, uniform (1), the torsion alternatives (2) and the literal exclusion tested. |
| statement | [Application](#application) | Definition of the dependent count and all ideal weights, (3)–(4), large residue degrees, exact order and both qualifications. |
| argument | [Proof inputs](#inputs) | Origin of the method, changed hypotheses and limits of the fixed-field comparison. |
| argument | [Weights](#weights) | Field extension, norms, positive valuations, projective conventions and (5) for triples and quadruples. |
| argument | [Counterexample](#counterexample) | All factor, degree, power, measure and diagonal limit checks for even indices. |
| argument | [Field cost](#cost) | Uniform growth, basis and discriminant estimates (6)–(8), unit triple, order of limits and (2). |
| argument | [Binomials](#binomials) | Dependence up to torsion, number of partners, reciprocal case and the conditional degree estimate excluding (9). |
| argument | [Curves](#curves) | Fixed Laurent factors, unimodular coordinates, edge root and both estimates in (10). |
| argument | [Interpolation](#fiber) | Dimension (11), relation (12), actual nonvanishing, omitted primes and the triple contradiction. |
| argument | [Four terms](#four-terms) | Dominance, avoidance, exact signed norm, unequal orders and uniform gcd limit. |
| argument | [Decomposition orbits](#orbits) | Stabilizers, ramification, (13), summation over all primes and (3). |
| argument | [Equal twists](#diagonal) | Exact order, Frobenius fibers, full valuations, (4), squeeze (14) and the two large-degree consequences. |
| argument | [Limits](#limits) | Loss for two independent twists, arithmetic inputs and the scope of the negative result. |
| dependency | [Equal fields](../audits/literature/Ope26u/Yin_U001.md#equal-field) | Formula (1) with relative bound one, exceptional equation, quantifier order and uniform cost. |
| dependency | [Normalization](../audits/literature/Ope26u/Yin_U001.md#normalization) | Formula (2), fractions, all embeddings, finite minima, radical and unit specialization. |
| dependency | [Evidence](../audits/literature/Ope26u/Yin_U001.md#evidence) | Immediate dependencies, challenge and solution distinction, external comparison and scope of acceptance. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle formula with integrable zeros, multiplicativity, coefficient bound and absolute height. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Integer orders, absolute prime norms and residue weights. |
| dependency | [Smy71 inspection](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the 1971 proof inspection and the endpoint qualification. |
| dependency | [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, hypotheses, contrapositive and threshold for nonreciprocal minima. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 with the respective degrees of the starting unit and the monomial unit in (9). |
| dependency | [Stacks Project](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED for the degree sum, decomposition group and surjectivity on finite residue fields. |
| dependency | [Ideal norms](../literature/pdf/Sut21c.pdf#page=4) | Pages 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for principal ideals, products, primes and extension. |
| dependency | [Height formulas](../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1, pp. 8–9, orders, projective pairs, inversion, products and powers. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#statement) | Uniform (1) for simple primitive weight and cyclotomic log norm, with their normalizations. |
| dependency | [Small twists](Yin_C_G0933_v2.md#twists) | Product and comparison (6) for the precise cutoff, discriminant (7) and radical descent (8). |
| dependency | [Exact order](Yin_C_G0933_v2.md#simple) | Simple valuation estimate, separability away from the index and equality of valuations at exact order. |
| dependency | [Selected v2 decision](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Exact argument and independent coverage adopted for the reused result. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Torsion labels and dependence for singleton quotient classes. |
| support | [Determinant bound](../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 and (3), pp. 257–258, transposed Hadamard bound and method. |
| support | [CZ05](../audits/literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, p. 7, fixed field and places, finite-place convention and comparison only. |
| support | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Independent v2 proof and triple coverage at the matching text, used for (6) of v2 and (14) of v4. |
| support | [Grid curves](Yin_C_G0917_v186.md#curves) | Original fixed-curve quantifiers and height scale. |
| support | [Grid coordinates](Yin_C_G0917_v186.md#coordinates) | Provenance of the edge basis and root height bound. |
| support | [Grid interpolation](Yin_C_G0917_v186.md#interpolation) | Provenance of the dimension and nonvanishing steps. |
| support | [Grid quadruple](Yin_C_G0917_v186.md#intersection) | Original parametrization and changed signs. |
| support | [Grid local comparison](Yin_C_G0917_v186.md#local) | Role of positivity at infinity in the earlier bound. |
| support | [R1814](../audits/reviews/Yin_R_G1814_v1.md#finding) | Earlier conditional curve and four-term checks only. |
| support | [Observations](Yin_C_G0910_v16.md#observations) | Rank defect on the reciprocal perturbation space. |
| review | [R1818](../audits/reviews/Yin_R_G1818_v1.md#finding) | Independent whole-proof review of the counterexample, field costs, exceptional polynomial, uniform estimates and decomposition-orbit applications, including the primary external statement and reported verification evidence. |

## Current assessment

[Selected decision](#decision-common-powers-of-conjugates)
