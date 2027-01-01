---
author: Yin
---

# Signs of Artin zero multiplicities and the number of cycles needed for Frobenius returns

<a id="origin"></a>
## Two uses of the inversion character

On 1 January 2027 UTC I developed this candidate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked how the proposed arithmetic tensor curve could improve the estimates for small Mahler measure through splitting or a relative discriminant.
In the preceding strategy search I proposed testing the signs after cancelling the base discriminant and counting cycles on the original inverse pairs.
Here I give the two arguments with their separate hypotheses.
The [character and Euler product in C387 v2](Yin_C_G0387_v2.md#matching-induced-character) give a nonnegative prime sum and an obstruction to using its [first moment alone](Yin_C_G0387_v2.md#matching-scalar-moment-stop).
The questions here concern the signed zero measure of that product and the cost of selecting suitable primes even with more general class functions.

<a id="statement"></a>
## The spectral and arithmetic bounds

Use natural logarithms and the [Haar probability integral of Den09, arXiv v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(f(X)=a\prod_i(X-z_i)\), the [one-variable deduction](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(f)=\log|a|+\sum_i\log\max(1,|z_i|).
\]
The sum counts multiplicity, including zeros at the origin and on the unit circle.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2s\ge4\), with constant term one and \(\mu=m(P)>0\).
Let \(\Omega\) be its set of roots, choose \(\alpha\in\Omega\) and put
\[
 K=\mathbb Q(\alpha),\qquad F=\mathbb Q(\alpha+\alpha^{-1}),\qquad
 L=\mathbb Q(\Omega)\subset\mathbb C,\qquad G=\operatorname{Gal}(L/\mathbb Q).
\]
Reciprocity and irreducibility give an automorphism of \(K\) taking \(\alpha\) to \(\alpha^{-1}\).
It fixes \(F\) and exchanges the two distinct roots of \(X^2-(\alpha+\alpha^{-1})X+1\), so \([K:F]=2\) and \([F:\mathbb Q]=s\).
Define
\[
 M(g)=\#\{\beta\in\Omega:g\beta=\beta^{-1}\},\qquad
 C(g)=\#\{\text{cycles of }g\text{ on the }s\text{ inverse pairs}\}.
\]
Count fixed points as cycles.
Write \(r=\#\{\beta\in\Omega:|\beta|=1\}\), \(D_E=|\operatorname{disc}E|\) for an absolute field discriminant and \(A=\log N_{F/\mathbb Q}\mathfrak d_{K/F}\) for the logarithm of the norm of the relative discriminant ideal.

**Signs.**
Assume the [primitive explicit formula and zero hypotheses](#formula) for the finite Galois group \(G\).
For \(E=F,K\), let \(N_E\) count the nontrivial zeros of \(\zeta_E\) by their real ordinates on the critical line with multiplicity.
Then the positive and negative parts of
\[
                         \nu=2N_F-N_K
\]
both have infinite mass.
The same conclusion holds for the signed measure of every nonzero real-valued virtual character of degree zero under the corresponding hypotheses.
For every real even nonnegative \(\phi\in C_c^\infty((-\log 2,\log 2))\) with \(\phi(0)=1\) and \(\widehat\phi\ge0\), one has
\[
 \int\widehat\phi\,d\nu=-A+B_\phi-r c_\phi,\qquad
 \int\widehat\phi\,d|\nu|\ \ge\ A+r c_\phi-B_\phi,                       \tag{1}
\]
where \(B_\phi=\int_{\mathbb R}2\cosh(x/2)\phi(x)\,dx\) and \(c_\phi=\int_{\mathbb R}\phi(x)/(4\cosh(x/2))\,dx>0\).
In particular a fixed such test costs at least a positive constant times \(d\) in absolute variation for large Salem degrees, where \(r=d-2\).

**Returns.**
For \(m,B\ge1\) integral let \(W_B(m)\) be the [sum over unramified primes](#returns) of the guaranteed valuation contributions at exponent \(m\).
For \(B=1\) it uses every Frobenius power sending a root to itself or its inverse for which the corresponding \(p^j-1\) or \(p^j+1\) divides \(m\).
For larger \(B\) it allows divisibility into \(\ell m\) with \(1\le\ell\le B\) and requires the actual return modulo the chosen prime at exponent \(m\).
Let \(\tau(m)\) count positive divisors and let \(R(Y)\) be the largest \(C(g_p)\) over rational primes \(p\le Y\) unramified in \(L\), where \(g_p\) is an arithmetic Frobenius.
Set the empty maximum to zero.
Then
\[
 W_B(m)\le 6B(1+\log B)\tau(m)\log(1+Bm)R(1+Bm).                       \tag{2}
\]
For integers \(a\ge1,\ T\ge2\) one has
\[
 U_B(a,T)=\binom{T}{2}^{-1}\sum_{h=1}^{T-1}(T-h)W_B(ah)
 \le \frac{d\log T}{T-1}+\frac{a(T+1)}3\mu .                          \tag{3}
\]

Consider any sequence with \(d\to\infty\).
Fix \(0\le\theta<1/2\) and a positive target \(\lambda_d\le1\) with \(\log(1/\lambda_d)=o(\log d)\).
Allow \(P,B,a,T\) to vary along the sequence with \(1\le B\le d^\theta\).
For (3) alone to certify \(\mu\ge\lambda_d\) one needs
\[
 U_B(a,T)\ge\frac{d\log T}{T-1}+\frac{a(T+1)}3\lambda_d .              \tag{4}
\]
Every such choice satisfies
\[
 aT\le d^{1+\theta+o(1)},\qquad R(1+BaT)\ge d^{1/2-\theta-o(1)} .      \tag{5}
\]
The estimates are uniform in the choices for the given \(\theta,\lambda_d\).

**Group proportions.**
Suppose the image on the inverse pairs preserves \(u\) blocks of size \(b=s/u\) and contains the product of their independent natural alternating groups, with \(b\ge2\).
Put \(H_b=\sum_{i=1}^b1/i\).
For uniform \(g\in G\) and real \(R\ge uH_b\),
\[
 \Pr(C(g)\ge R)\le 2^u\left(\frac{e uH_b}{R}\right)^R.                 \tag{6}
\]
On [shrinking strict records](#records) one may take \(u\ll(\log(3d))^{36}\) eventually, subject to the stated project inputs there.
Thus (4) requires a prime in a set of group proportion at most \(\exp(-d^{1/2-\theta-o(1)})\) in the sense made precise [below](#cycles).
The [class function estimate](#comparison) quantifies the loss for separate absolute character errors.
Equations (2)–(6) use no hypothesis about zeros.

<a id="formula"></a>
## The conditional explicit formula

I use the 30 December 2026 edition of Paper I at the [finite Galois interface of Ope26af](../audits/literature/Ope26af/readme.md#zeros).
[Theorem 8.8(1), p. 152](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=152) specifies arithmetic Frobenius at unramified primes.
[Section 8.4, pp. 154–155](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=154) defines the measures and states Lemma 8.10 and Proposition 8.11.
Formula (8.5) pairs squared Hilbert–Schmidt norms with individual measures.
The following assumptions isolate the analytic inputs from Lemma 8.10 and [Lemma 8.12, (8.6), pp. 156–157](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=156).
The critical line and holomorphy assertions used there remain hypotheses here.

For each irreducible complex representation \(\rho\) of \(G\) used in a character expansion, use its primitive Artin function with inertia invariants at every finite prime.
Write \(I_p\) for inertia at a chosen place over \(p\) and \(\varphi_p\) for a lift of arithmetic Frobenius in its decomposition group.
Define
\[
 u_\rho(p,j)=\operatorname{tr}\big(\rho(\varphi_p^j)|V_\rho^{I_p}\big),
 \qquad m_\rho=\dim V_\rho^G,\qquad d_{\rho,\pm}=\dim V_\rho^{c=\pm1},
\]
where \(c\) is complex conjugation on \(L\).
Changing the lift acts trivially on inertia invariants, and a change of place conjugates the action together with its invariant subspace.
Write \(q_\rho\) for the absolute Artin conductor and assume the completion
\[
 q_\rho^{z/2}\Gamma_{\mathbb R}(z)^{d_{\rho,+}}
 \Gamma_{\mathbb R}(z+1)^{d_{\rho,-}} L(z,\rho),\qquad
 \Gamma_{\mathbb R}(z)=\pi^{-z/2}\Gamma(z/2),
\]
is meromorphic on \(\mathbb C\), has orders \(-m_\rho\) at zero and one, is holomorphic elsewhere and has all its zeros on \(\Re z=1/2\).
Set \(N_\rho=\sum_{t\in\mathbb R}\operatorname{ord}_{1/2+it}L(z,\rho)\,\delta_t\), using positive orders for zeros and negative orders for poles.
Assume these measures are locally finite of polynomial growth, with \(N_{\bar\rho}\) the reflection of \(N_\rho\).
The sum includes ordinates of both signs and counts the origin once with its full order.

For every \(\psi\in C_c^\infty(\mathbb R)\), use \(\widehat\psi(t)=\int_{\mathbb R}\psi(x)e^{itx}\,dx\).
With \(D(z)=\Gamma_{\mathbb R}'(z)/\Gamma_{\mathbb R}(z)\), assume
\[
\begin{aligned}
 \int\widehat\psi\,dN_\rho
 &=m_\rho\int_{\mathbb R}2\cosh(x/2)\psi(x)\,dx+(\log q_\rho)\psi(0)\\
 &\quad+\frac1\pi\int_{\mathbb R}\widehat\psi(t)
       \Re\big(d_{\rho,+}D(1/2+it)+d_{\rho,-}D(3/2+it)\big)\,dt\\
 &\quad-\sum_{p,\ j\ge1}\frac{\log p}{p^{j/2}}
   \big(u_\rho(p,j)\psi(j\log p)+\overline{u_\rho(p,j)}\psi(-j\log p)\big).
\end{aligned}\tag{7}
\]
Here \(p\) runs through all rational primes.
The sum has only finitely many nonzero terms for each test.
Complex tests follow by linearity.

For a real-valued virtual character \(V=\sum_\rho n_\rho\chi_\rho\) with integer coefficients, extend \(N,u,m,d_\pm\) and \(\log q\) by this same linear combination.
Interpret \(N_V\) locally on bounded Borel sets and integrate rapidly decreasing tests against its two parts separately.
Polynomial growth makes both integrals absolutely convergent.
In particular \(u_V(p,j)\) is real since the averaging projection onto inertia invariants gives the mean of \(V(\varphi_p^j i)\) over \(i\in I_p\).
For \(E=K,F\) the permutation character \(\chi_E\) uses all embeddings \(E\hookrightarrow\mathbb C\), with both members of each complex pair.
Its two dimensions at infinity are \(r_1(E)+r_2(E)\) and \(r_2(E)\), with \(r_1\) real embeddings and \(r_2\) complex pairs.
The [permutation and direct sum identities in JR17, §§2.2, 2.4–2.5, (2.3)](../audits/literature/JR17/Yin_U001.md#jr17-u001) identify the Euler product for \(\chi_E\) with \(\zeta_E\) and its conductor with \(D_E\).
Under the analytic assumptions, uniqueness of continuation gives \(N_{\chi_E}=N_E\), adding multiplicities at every common ordinate.

By [C387 v2, (1)](Yin_C_G0387_v2.md#matching-induced-character), \(M=2\chi_F-\chi_K\) has degree zero and trivial multiplicity one.
Indeed twice the number of fixed inverse pairs minus the number of fixed roots leaves two for each exchanged pair, and both permutation actions are transitive.
By [the quadratic discriminant formula](Yin_C_G0345_v73.md#relative),
\[
 N_M=\nu,\qquad \log q_M=2\log D_F-\log D_K=-A,\qquad
 d_{M,+}=-d_{M,-}=M(c)/2=r/2 .
\]
The last count holds because \(\bar\beta=\beta^{-1}\) exactly on the circle.
These quantities are invariant under changing the embedding of \(L\), which conjugates \(c\).
The genuine characters \(\chi_F\) and \(\chi_K-\chi_F\) have conductors \(D_F\) and \(D_K/D_F\) and degrees \(s,s\) by [C387 v2, (7)](Yin_C_G0387_v2.md#matching-small-field-euler-product).
Their absolute conductor costs in logarithms add to \(\log D_K\).
The cancellation to \(-A\) uses their difference.

<a id="gamma"></a>
## The gamma term at time zero

For \(V\) of degree zero put \(k=d_{V,+}=-d_{V,-}\).
We need the gamma contribution in (7) on tests meeting zero.
For \(\Re z>0\),
\[
 D(z)-D(z+1)=\sum_{n\ge0}\left(\frac1{z+1+2n}-\frac1{z+2n}\right)
              =-\int_0^\infty\frac{e^{-zx}}{1+e^{-x}}\,dx .             \tag{8}
\]
To see the cancellation of constants in the partial fractions used on p. 157, start with
\[
 \int_0^N t^{w-1}(1-t/N)^N\,dt=\frac{N^w N!}{w(w+1)\cdots(w+N)}
 \qquad(\Re w>0).
\]
The equality follows by successive integration by parts.
The integral and its derivative tend to \(\Gamma(w)\) and \(\Gamma'(w)\) by domination with \(t^{\Re w-1}e^{-t}(1+|\log t|)\).
The limit is nonzero since the logarithm of the modulus of the product on the right is \(\Re w(\log N-\sum_{j=1}^N1/j)+O_w(1)\), by expanding \(\log|1+w/j|\) to first order with summable errors.
Taking logarithmic derivatives with respect to \(z\) at \(w=z/2,(z+1)/2\) and subtracting cancels both \(\log N\) and the common constant from \(\pi^{-z/2}\).
This gives the series in (8).
Integrating each difference of exponentials and summing the geometric series gives the integral there, with the sum of absolute integrands bounded by \(e^{-\Re z\,x}/(1+e^{-x})\).

At \(z=1/2+it\), the real part in (8) equals \(-\int_0^\infty \cos(tx)/(2\cosh(x/2))\,dx\).
The kernel is integrable and \(\widehat\psi\) decays rapidly by integration by parts.
For the inversion constant, insert \(e^{-\eta|t|}\) in \(\int\widehat\psi(t)e^{-itx}\,dt\) for \(\eta>0\).
Integrating first in \(t\) gives the convolution with \(2\eta/(\eta^2+x^2)\), whose mass is \(2\pi\) and whose mass outside every neighborhood of zero tends to zero as \(\eta\downarrow0\).
Thus the undamped integral equals \(2\pi\psi(x)\) by dominated convergence on the transform side and continuity on the convolution side.
Interchanging the integrals in the gamma term and using \(\int\widehat\psi(t)\cos(tx)\,dt=\pi(\psi(x)+\psi(-x))\) now gives
\[
                     -k\int_{\mathbb R}\frac{\psi(x)}{2\cosh(x/2)}\,dx .
\]
Thus there is no further term supported at zero.
Taking \(V=M\) and \(\psi=\phi\) excludes every prime power and gives (1).
Such tests exist by taking the autocorrelation of a nonzero real nonnegative smooth function supported in \((-\log(2)/2,\log(2)/2)\) and dividing by its squared \(L^2\) norm.
The transform is a nonnegative squared modulus after this normalization.

<a id="signs"></a>
## Prime logarithms separate the two signs

Fix the field \(L\) and a nonzero real-valued virtual character \(V\) of degree zero.
Let \(\nu_V^+\) and \(\nu_V^-\) collect the positive orders and absolute negative orders of \(N_V\) after combining all contributions at each ordinate.
Fix a finite set \(S\) of unramified rational primes and take \(x_0=0,\ x_p=\log p\) for \(p\in S\).
For a test \(\phi\) as in (1), put
\[
 H_{ij}(\varepsilon)=
 \int e^{it(x_i-x_j)}\varepsilon\widehat\phi(\varepsilon t)\,dN_V(t)
 \qquad (i,j\in\{0\}\cup S).
\]
Each positive measure in the difference gives a positive semidefinite matrix by integration of the outer product of \((e^{itx_i})_i\) against a nonnegative weight.

Apply (7) to \(\psi(x)=\phi((x-x_i+x_j)/\varepsilon)\).
For fixed \(V,S\), the pole and gamma integrals tend to zero by boundedness on the compact region used and the shrinking length of support.
The conductor survives exactly on the diagonal.
Prime power logarithms and their negatives form a locally finite set.
For different primes \(p,q\) the ratio \(p/q\) is neither an integer nor the reciprocal of one, so only entries between \(0\) and \(\log p\) retain a prime term.
The center value of \(\phi\) is one and \(u_V(p,1)=V(g_p)\).
Consequently, as \(\varepsilon\downarrow0\),
\[
 H(\varepsilon)\longrightarrow
 \begin{pmatrix} l&-v^{\mathsf T}\\-v&lI\end{pmatrix},
 \qquad l=\log q_V,\qquad v_p=V(g_p)\frac{\log p}{\sqrt p}.              \tag{9}
\]
On the span of the first coordinate and the direction \(v\ne0\) the eigenvalues are \(l\pm\|v\|_2\).

Choose a conjugacy class on which \(V\ne0\).
For this fixed \(L/\mathbb Q\) the [counting form of Chebotarev in KW22, arXiv v2, §1, first display on p. 1](../audits/literature/KW22/Yin_U001.md#kw22-u001) gives \(\gg_{L,V} X/\log X\) unramified primes of that class in \((X,2X]\) for large \(X\), by subtraction at the endpoints.
Their sum of \(v_p^2\) is \(\gg_{L,V}\log X\).
Take a finite \(S\) with \(\|v\|_2>|l|\) before shrinking \(\varepsilon\).
If either part \(\nu_V^\pm\) had finite mass, each of its entries would be bounded in modulus by \(\varepsilon\|\widehat\phi\|_\infty\nu_V^\pm(\mathbb R)\), hence would vanish in the limit.
The limit would be positive or negative semidefinite, contrary to (9).
This proves the assertion for \(V\), including \(M\) since \(m_M=1\).
The choice of \(S\) gives no uniform least-prime estimate.

<a id="example"></a>
## A two-point test with trivial relative discriminant

Use [the degree-ten polynomial in C388, (13)](Yin_C_G0388_v1.md#lehmer-nonregular-joint-control),
\[
 P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1=X^5Q(X+X^{-1}),
 \qquad Q(Y)=Y^5+Y^4-5Y^3-5Y^2+4Y+3 .
\]
Modulo two, \(Q\) has no linear factor and its remainder modulo \(Y^2+Y+1\) is \(Y\).
Hence it is irreducible of degree five since any proper factorization has a factor of degree at most two.
As \(Q(0)=3\) and \(Q(2)=-1\), it has a root in \((0,2)\) and another above two.
For the root \(t>2\), the embedding taking \(t\) to the root in \((0,2)\) makes \(t^2-4\) negative, so it is a nonsquare in \(\mathbb Q(t)\).
Adjoining a solution of \(X^2-tX+1=0\) gives degree ten, proving irreducibility of \(P\), and the solution above one gives positive measure.
Since \(P(1)=-1,\ P(-1)=1\), the [relative order discriminant bound](Yin_C_G0345_v73.md#relative) gives \(A=0\).

Modulo three one has \(Q(Y)=Y(Y^4+Y^3+Y^2+Y+1)\), squarefree by separability of \(Y^5-1\) and the nonzero constant term of the quartic.
Neither \(2\) nor \(-2\) is a zero modulo three.
Each trace root therefore gives two distinct inverse roots and \(\gcd(P,P')=1\) in \(\mathbb F_3[X]\).
Inertia fixes all roots since their reductions are distinct, so three is unramified in \(L\).
In \(X^4-1=(X-1)(X+1)(X^2+1)\) the linear factors are absent from \(P\), and \(X^2+1\) gives trace zero.
Thus \(\gcd(P,X^4-1)=X^2+1\).
Since \(g_3\beta\) reduces to \(\beta^3\), distinct reduction makes \(\beta^4\equiv1\) equivalent to \(g_3\beta=\beta^{-1}\).
Hence \(M(g_3)=2\), and (9) with \(S=\{3\}\) has eigenvalues \(\pm2\log(3)/\sqrt3\).

<a id="returns"></a>
## Returns at a common exponent

For every rational prime \(p\) unramified in \(L\) fix a prime \(\mathfrak P\) above it and use \(g_p=\varphi_p\).
For \(m,B\ge1\) integral let \(D_{p,B}(m)\) count the roots \(\beta\in\Omega\) such that \(\beta^m\equiv1\bmod\mathfrak P\) and for some integers \(j\ge1,\ 1\le\ell\le B\) and sign \(\sigma\in\{1,-1\}\),
\[
                g_p^j\beta=\beta^\sigma,\qquad p^j-\sigma\mid\ell m .
                                                                         \tag{10}
\]
Count each root once at \(p\), regardless of the number of witnesses.
Conjugation transports the whole condition to any other choice of \(\mathfrak P\).
For \(\ell=1\) the congruence follows from (10) since \(\beta\) is a unit and \(g_p^j\) acts by raising residues to \(p^j\).
For larger \(\ell\) the congruence is a separate requirement.
Write \(v_p\) for the ordinary exponent on integers and put
\[
 W_B(m)=\sum_{p\ \mathrm{unramified\ in}\ L}
       (1+v_p(m))D_{p,B}(m)\log p,\qquad
 C_m=\big|N_{K/\mathbb Q}(\alpha^m-1)\big|.
\]
Only primes up to \(1+Bm\) occur by (10).
The norm is a positive integer since the roots are nontorsion.

The residue order of any counted root is prime to \(p\), so it already divides \(m/p^{v_p(m)}\).
With the valuation normalized by \(v_{\mathfrak P}(p)=1\), unramifiedness gives depth at least one at this exponent.
Raising an element congruent to one at depth \(a_0\ge1\) to its \(p\)-th power gives depth at least \(\min(a_0+1,pa_0)\ge a_0+1\) by the binomial expansion.
This includes \(p=2\).
Multiplying over all \(d\) original embeddings and using integrality for the other roots gives \(v_p(C_m)\ge(1+v_p(m))D_{p,B}(m)\), since \(v_{\mathfrak P}\) agrees with \(v_p\) on rational numbers.
Summing with weights \(\log p\) gives \(W_B(m)\le\log C_m\), extending the [single prime argument in C383, (10)](Yin_C_G0383_v1.md#matching-union-local-cost).
A prime dividing the index of the power basis is allowed if unramified in \(L\).

For each contributing \(p\) take the largest witnessing \(j_p\) over all counted roots.
A counted root belongs to a pair in a cycle of length dividing its witnessing \(j\), hence of length at most \(j_p\).
Thus \(D_{p,B}(m)\le2j_p C(g_p)\), even when different roots use different witnesses.
Also \(j_p\log p\le\log(1+Bm)\).
For a fixed \(\ell\), each divisor of \(\ell m\) and sign in (10) determine at most one prime power and hence at most one rational prime.
The number of contributing primes is at most
\[
 2\sum_{\ell\le B}\tau(\ell m)
 \le 2\tau(m)\sum_{\ell\le B}\tau(\ell)
 \le 2\tau(m)B(1+\log B).
\]
Here the first inequality follows prime by prime from \(1+i+j\le(1+i)(1+j)\), and the last counts multiples of each possible divisor.
As \(\sum_p v_p(m)\le\tau(m)-1\) by expanding \(\prod_{p\mid m}(1+v_p(m))\), summing the depth factors proves (2).

<a id="norms"></a>
## The size of the required prime contributions

Use the determinant estimate in [C147 v6](Yin_C_G0147_v6.md#harmonic), with its parameter \(K\) replaced by \(T\), before discarding any factors.
The underlying analytic inequality is given in [Dubickas, §3, printed p. 283](../literature/pdf/Dub01.pdf#page=5).
For \(V_T(z)=\prod_{h=1}^{T-1}(1-z^h)^{T-h}\) it gives
\[
 |V_T(z)|\le T^{T/2}\max(1,|z|)^{T(T^2-1)/6}.
\]
Indeed on the circle its modulus is that of the Vandermonde determinant on \(1,z,\ldots,z^{T-1}\), with each row of norm \(\sqrt T\).
Bounding the determinant by the product of row norms gives the estimate on the circle.
The maximum principle on the disk applied to the polynomial and its reverse gives it everywhere.
Multiplying at \(z=\beta^a\) over every \(\beta\in\Omega\) gives
\[
 \sum_{h=1}^{T-1}(T-h)\log C_{ah}
 \le \frac{dT}{2}\log T+\frac{T(T^2-1)}6 a\mu .
\]
This keeps the full degree even if some powers coincide.
Division by \(\binom{T}{2}\) and the valuation bound give (3).

For the uniformity in (5), write \(X=aT,\ Y=1+BX\).
For every \(\epsilon>0\) one has \(\tau(n)\le c_\epsilon n^\epsilon\) for all \(n\ge1\).
Indeed \(1+j\le2^j\le p^{\epsilon j}\) once \(p^\epsilon\ge2\), and each of the finitely many remaining primes has \(\sup_{j\ge0}(1+j)p^{-\epsilon j}<\infty\).
Since the weights in (3) sum to one after normalization, (2) implies, for every fixed \(0<\epsilon<1\),
\[
 U_B(a,T)\ll_\epsilon R(Y)B^{1+\epsilon}X^\epsilon .                     \tag{11}
\]
Use the divisor bound with exponent \(\epsilon/2\) and absorb \((1+\log B)\log Y\) into \(O_\epsilon((BX)^{\epsilon/2})\).

If (4) holds, then \(U_B(a,T)\ge X\lambda_d/3\).
Using \(R(Y)\le d/2\) in (11) gives
\[
 X^{1-\epsilon}\ll_\epsilon d^{1+\theta(1+\epsilon)}/\lambda_d .
\]
Take the upper limit of \(\log X/\log d\) along the successful choices and then let \(\epsilon\downarrow0\).
This gives the first assertion in (5).
In particular \(Y\le d^{1+2\theta+o(1)}\).
The sum on the right of (4) is at least \(2\sqrt{da\lambda_d\log(2)/3}\) by the arithmetic and geometric mean inequality.
Applying (11) again, first with fixed \(\epsilon\) and then letting it decrease to zero, gives the second assertion in (5).
All constants for fixed \(\epsilon\) are independent of the fields, primes and exponents.

<a id="records"></a>
## The action on strict records

Let \(\mathfrak m_n\) be the least positive logarithmic measure among all nonzero integer polynomials of degree at most \(n\).
A shrinking sequence of strict records has \(m(P)=\mathfrak m_d<\mathfrak m_{d-1}\) and \(\mu\to0\), with the leading sign chosen positive.
I use [C933 v35, (9) and the descent following it](Yin_C_G0933_v35.md#records) for the reduction from the unrestricted question and for the properties of these records.
They have \(d\to\infty\), eventually satisfy the hypotheses on \(P\) above and retain degree \(d\) at every positive power.
In particular distinct roots have nontorsion quotient, so the multiplicative labels of [C345 v270, (1)](Yin_C_G0345_v270.md#statement) are exactly the inverse pairs, with no compression of the original orbit.
Using the ceiling \(\mu\le1\) and [C901 v150, (2)](Yin_C_G0901_v150.md#statement) as in [C995 v1](Yin_C_G0995_v1.md#actions), the image \(H\) on the pairs satisfies
\[
        (A_b)^u\le H\le S_b\wr S_u,\qquad
        ub=d/2,\qquad u<16\mu^2(29920\log(8d))^{36}.                     \tag{12}
\]
The application to records is conditional on the cited reduction and group estimates, including the inputs to their proofs at the inspection levels recorded there.
In particular (6) itself only needs the displayed group inclusions.
For large \(d\), \(b\ge4\), so a three-cycle on one block fixes a pair and acts nontrivially.
Thus the faithful transitive action is nonregular.
The [regular trace assumption in C389](Yin_C_G0389_v1.md#regular-trace-joint-error-gate) fails eventually, even on the Salem branch.

<a id="cycles"></a>
## A bound for the proportion of permutations with many cycles

A uniform element of \(G\) projects to a uniform element of \(H\).
Fix identifications of the blocks with \(\{1,\ldots,b\}\).
Condition on a coset of \((A_b)^u\) in \(H\).
The block permutation is then fixed and the maps from each block to the next are independent uniform permutations in prescribed parity classes, by right multiplication by independent uniform elements of \(A_b\).
For a cycle of blocks the product around that cycle is uniform in one parity class, by conditioning on all but one map.
Each cycle of this product corresponds to exactly one cycle on the union of the blocks since the successive returns to the first block follow the product.
Different cycles of blocks use disjoint maps.

For a uniform permutation of \(b\) letters let \(J_b\) count its cycles.
Inserting the last letter into a permutation of \(b-1\) letters as a singleton or after one of the \(b-1\) existing letters gives every permutation exactly once.
Hence for \(z\ge1\)
\[
 \mathbb E z^{J_b}=\prod_{i=1}^b\left(1+\frac{z-1}{i}\right)
              \le \exp((z-1)H_b).
\]
Multiplication by a transposition exchanges the two parities.
Each parity has probability \(1/2\), so conditioning increases this upper bound by at most a factor two.
Multiplying over at most \(u\) cycles of blocks and removing the conditioning gives
\[
               \mathbb E z^{C(g)}\le 2^u\exp(uH_b(z-1)).
\]
On \(C(g)\ge R\) the integrand is at least \(z^R\).
Choosing \(z=R/(uH_b)\) proves (6).

To see the order of choices, fix \(\theta,\lambda_d\) first.
For given \(d\) and a triple \(B,a,T\) in the stated ranges, write \(J\) for the right side of (4) and set
\[
             D_*=6 B(1+\log B)\log Y\max_{1\le h<T}\tau(ah).
\]
Thus \(U_B(a,T)\le D_*R(Y)\) by (2).
Consider all triples with \(J\le D_*d/2\), a necessary condition for (4).
The divisor estimate used in (11) gives \(D_*\ll_\epsilon B^{1+\epsilon}X^\epsilon\).
Since \(J\ge X\lambda_d/3\), the triples form a finite set for each \(d\), by taking \(\epsilon=1/2\).
If the set is empty, (4) is impossible.
Otherwise, take the minimum \(R_d\) of \(J/D_*\) and the maximum \(Y_d\) of \(Y\) over that set.
The proof of (5) with \(J\le D_*d/2\) and \(J\ge2\sqrt{da\lambda_d\log(2)/3}\) gives \(R_d\ge d^{1/2-\theta-o(1)}\) and \(Y_d\le d^{1+2\theta+o(1)}\).
In particular these thresholds can be fixed before observing the primes.
Success of any triple in (4) forces some unramified \(p\le Y_d\) with \(g_p\) in
\[
                      \mathcal E_d=\{g\in G:C(g)\ge R_d\}.
\]
By (12), \(uH_b\ll(\log(3d))^{37}\).
For every \(0<\xi<1/2-\theta\), (6) therefore gives
\[
             \delta_d=\frac{|\mathcal E_d|}{|G|}
                \le \exp(-d^{1/2-\theta-\xi})
\]
eventually along the record sequence.
This is a statement about counting measure on each finite group.

<a id="comparison"></a>
## Separate errors for character sums

For a fixed finite group let \(\mathcal E\) be a conjugacy-invariant subset of proportion \(\delta\).
Consider a real-valued class function \(f=\sum_\rho a_\rho\chi_\rho\) written in distinct irreducible complex characters, with mean \(b_0=a_{\mathrm{triv}}>0\), satisfying \(f\le0\) outside \(\mathcal E\).
This requires \(\delta>0\).
With the uniform probability measure,
\[
 b_0\le\mathbb E(f\,1_{\mathcal E})\le\sqrt\delta\,\|f\|_2,\qquad
 \sum_{\rho\ne\mathrm{triv}}|a_\rho|
 \ge\left(\sum_{\rho\ne\mathrm{triv}}|a_\rho|^2\right)^{1/2}
 \ge b_0\sqrt{\delta^{-1}-1}.                                           \tag{13}
\]
For the last inequality, averaging the action on \(\operatorname{Hom}(V_\sigma,V_\rho)\) projects onto equivariant maps and its trace is \(\mathbb E(\chi_\rho\overline{\chi_\sigma})\).
A nonzero equivariant map between irreducibles is an isomorphism by its kernel and image, and an equivariant endomorphism is scalar by taking an eigenspace.
Thus these traces give orthonormality and \(\|f\|_2^2=\sum_\rho|a_\rho|^2\).

To test the use of (13), suppose the numerical set of triples is nonempty.
Give the unramified primes \(p\le x\) weights \(\log p\), with \(2\le x\le Y_d\), and take \(\mathcal E=\mathcal E_d\).
Positivity of \(\sum_p f(g_p)\log p\) would force a prime in the event.
Even granting the exact trivial contribution \(b_0\sum_p\log p\), consider charging every other sum \(\sum_p\chi_\rho(g_p)\log p\) an absolute error \(c\sqrt x\) with a fixed \(c>0\) and adding these errors with weights \(|a_\rho|\).
The resulting lower estimate for \(\sum_p f(g_p)\log p\) is at most
\[
             b_0\big(x\log x-c\sqrt x\sqrt{\delta_d^{-1}-1}\big).
\]
For large \(d\) this is negative throughout the indicated range, uniformly in \(f\), since \(Y_d\) is polynomially bounded.
The same calculation applies with larger error allowances or after pulling the event back along a surjection of finite groups, which preserves its proportion.
This comparison specifies a hypothetical error budget.
It gives no lower bound for actual character errors or for the least prime in the event.

<a id="scope"></a>
## What information is still needed

The [price comparison](../audits/literature/Ope26af/readme.md#price) of [Paper I, Theorem 2.2, pp. 14–15](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) concerns simultaneous approximation on common tensor powers.
Its [local laws](../audits/literature/Ope26af/readme.md#local) in [Theorem 3.1, p. 25](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) bound an average of local gains.
The [section construction](../audits/literature/Ope26ag/readme.md#sections) in [VII.A, Theorem 1.1, pp. 3–4](../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) uses prescribed words and normalized limiting ranks.
The [specialization comparison](../audits/literature/Ope26ah/readme.md#specialization) in [VII.B, Theorem 1.1, pp. 2–3](../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=2) starts with permitted split primes and specified diagrams.
These are comparisons of scope at the level of statements.
All four statements lie outside the premises of the two arguments.
Applying them here would require a construction relating their measurements to the signed measure or the actual valuations, with the prime range controlled as the field varies.

The [unramified quadratic construction of C901 v32](Yin_C_G0901_v32.md#statement) illustrates why the case \(A=0\) matters.
It takes sufficiently small reciprocal units to generators with trivial finite relative discriminant at a total measure multiplier at most four.
Its output need not be a strict record.
The sign argument applies to the resulting reciprocal generators under the same analytic hypotheses.
The use of (12) concerns the original records.

For a concrete remaining test, set \(a=1,\ B=\lfloor d^{1/3}\rfloor,\ T=\lceil\sqrt{d\log d}\rceil\).
At each \(1\le m<T\) count unramified prime and root pairs returning modulo \(\mathfrak P\) at \(m\) that have no witness in (10), with the same depth weight as in \(W_B(m)\).
Only prime divisors of \(C_m\) contribute.
The valuation argument and the determinant bound give the same upper estimate (3) for their weighted mean.
A lower bound \((1/2+\eta)\sqrt{d\log d}\) for that mean with fixed \(\eta>0\) along every shrinking record sequence would force \(\mu\ge3\eta-o(1)\), since \(d\log T/(T-1)\sim\sqrt{d\log d}/2\).
Obtaining such a lower bound remains open here.
Additional valuation depth, ramification, cancellations between character errors and other choices of arithmetic estimates remain outside the exclusion in (13).

## Assessment history

### Decision spectral-signs-and-return-counts

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:55 |
| status | proved |
| reason | I accept the signs and local variation estimate under the explicit spectral assumptions and the separate return estimates at their stated scopes after R3160 and R3161. Localization below the first prime and the translated tests account for both the conductor and the two signs. I checked the convention in Paper I, pp. 152 and 154, directly in addition to the inspections in the reviews. Counting Frobenius cycles uses the actual inverse pairs. The resulting group proportions give no bound for the first occurrence of a class. These conclusions supply neither the analytic hypotheses nor the missing contribution from larger cofactors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C387 v3](#statement) | The conditional signed spectral obstruction and the bounds on the selected unramified returns and group proportions. |
| argument | [Formula and assumptions](#formula) | Primitive orders, conductors and the inversion character. |
| argument | [Archimedean term](#gamma) | The two multiplicities and the kernel for the signed difference. |
| argument | [Signs](#signs) | Localization at prime logarithms and the two infinite masses. |
| argument | [Unramified example](#example) | The degree ten calculation with zero relative term. |
| argument | [Automatic returns](#returns) | The witnesses and the actual contribution at a prime. |
| argument | [Weighted sums](#norms) | The determinant bound and necessary growth of the cycle count. |
| argument | [Strict records](#records) | The block action used in the permutation estimate. |
| argument | [Group proportions](#cycles) | Counting cycles with the block restriction. |
| argument | [Separate estimates](#comparison) | The charge for summing the errors in absolute value. |
| argument | [Remaining mass](#scope) | The threshold for a complementary contribution. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [Ope26af](../audits/literature/Ope26af/readme.md#zeros) | The primitive explicit formula and zero statements used conditionally. |
| dependency | [JR17](../audits/literature/JR17/Yin_U001.md#jr17-u001) | Permutation representations, conductor arithmetic and zeta functions. |
| dependency | [KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) | Counting unramified primes in a fixed class for a fixed field. |
| dependency | [C387 v2](Yin_C_G0387_v2.md#matching-induced-character) | Identification of the inversion character. |
| dependency | [C387 v2](Yin_C_G0387_v2.md#matching-small-field-euler-product) | Degrees and conductors of the two genuine summands. |
| dependency | [C345 v73](Yin_C_G0345_v73.md#relative) | Quadratic relative discriminant and its upper bound. |
| dependency | [C388 v1](Yin_C_G0388_v1.md#lehmer-nonregular-joint-control) | The degree ten example. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | The determinant bound with triangular weights. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and preservation of degree. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | The alternating action on multiplicative labels. |
| dependency | [C901 v150](Yin_C_G0901_v150.md#statement) | The quantitative bound used in the block count. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | The induced action on inverse pairs. |
| support | [C387 v2](Yin_C_G0387_v2.md#matching-scalar-moment-stop) | Limit of the first moment. |
| support | [C383 v1](Yin_C_G0383_v1.md#matching-union-local-cost) | Single-prime comparison. |
| support | [C389 v1](Yin_C_G0389_v1.md#regular-trace-joint-error-gate) | The scope of the regular trace assumption. |
| support | [C901 v32](Yin_C_G0901_v32.md#statement) | Unramified quadratic construction. |
| support | [Ope26ag](../audits/literature/Ope26ag/readme.md#sections) | The conditions for interpolation at independent positions. |
| support | [Ope26ah](../audits/literature/Ope26ah/readme.md#specialization) | The joint ranks needed for specialization. |
| review | [R3160](../audits/reviews/Yin_R_G3160_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3161](../audits/reviews/Yin_R_G3161_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-spectral-signs-and-return-counts)
