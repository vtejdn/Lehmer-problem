---
author: Yin
---

# A uniform lower bound for the largest Mahler measure in a system of rational equations

<a id="origin"></a>
## Coupling every pair of coordinates

On 1 January 2027 UTC I proposed [the system in S102](../strategies/Yin_S_G0102.md#mechanism) as a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I developed the following argument in the subsequent proof assignment.
The question is whether the coordinates can all have small total measure when the number of rational factors in each interaction can grow along with the number of coordinates.
The first obstruction comes from the winding number on an annulus.
When the number of coordinates grows, a second comparison on a wider annulus forces many power sums to vanish.
The equations then determine the remaining coefficients by comparing two Laurent expansions.
With a bounded number of coordinates the first surviving frequency on a circle of limiting phases gives the obstruction.

<a id="statement"></a>
## The rational functions and the simultaneous bound

Write \(\mathbb T=\{Z\in\mathbb C:|Z|=1\}\) and use natural logarithms and the [Haar probability normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(f(X)=c\prod_j(X-\alpha_j)\) put
\[
 m(f)=\int_0^1\log|f(e^{2\pi i t})|\,dt
     =\log|c|+\sum_j\log^+|\alpha_j|,\qquad
 \log^+v=\log\max(1,v)\quad(v\ge0).
\]
After removing the monomial at zero, the centered formula in [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the [one-variable root sum](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
It counts roots with multiplicity and includes zeros on the circle.
For \(z\ne0\) algebraic take its primitive integer minimal polynomial \(p_z\) with positive leading coefficient and write
\[
 m(z)=m(p_z),\qquad h(z)=m(z)/[\mathbb Q(z):\mathbb Q].
\]
Here \(h\) is the [absolute logarithmic Weil height of Smy08, arXiv v2, §§1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Let \(n,g,L\) be positive integers and let \(\epsilon\in\{1,-1\}\).
Choose positive integers \(s_1,\ldots,s_g\), allowing repetitions, with \(\sum_{\ell=1}^g 1/s_\ell\le1\).
Set
\[
 B_s(T)=T^3-100s^2T^2+22sT-1,\qquad B_s^*(T)=T^3B_s(1/T),
 \qquad
 R(T)=T^{1-g}\prod_{\ell=1}^g\frac{B_{s_\ell}(T)}{B_{s_\ell}^*(T)}.
\]
Let \(z_1,\ldots,z_n\) be pairwise distinct nonzero algebraic numbers with every ratio in the domain of \(R\) and
\[
                 z_i^L=\epsilon\prod_{j=1}^n R(z_i/z_j)
                 \qquad(1\le i\le n).     \tag{1}
\]
Suppose at least one coordinate is nontorsion, meaning it is not a root of unity.

There are absolute constants \(\delta,\eta_0>0\) such that
\[
                  \boxed{\ \max_i m(z_i)\ge\delta.\ }     \tag{2}
\]
More precisely, if all coordinates are algebraic units, then for \(K=\mathbb Q(z_1,\ldots,z_n)\)
\[
 \boxed{\ \eta=\max_{i,\ \sigma:K\hookrightarrow\mathbb C}
                   \big|\log|\sigma z_i|\big|\ge\eta_0.\ }     \tag{3}
\]
The constants are independent of all the integer parameters and of the fields of the coordinates.
In particular, if a tuple satisfying (1) consists of distinct conjugates of one nontorsion number, its total measure at every selected position is at least \(\delta\).

<a id="units"></a>
## Reduction to small radial displacements at all embeddings

We average over the embeddings of \(K\) with equal weights, counting both embeddings in a complex pair.
For any subfield \(E\subseteq K\), each embedding of \(E\) extends to exactly \([K:E]\) embeddings of \(K\).
Indeed, adjoining one generator gives all roots of the transformed minimal polynomial, distinct in characteristic zero, and the counts multiply along a tower, as in [C904 v271](Yin_C_G0904_v271.md#phases) with the [characteristic zero separability recalled from Mil22, p. 37](../audits/literature/Mil22/readme.md#finite-splitting-field).
Consequently a nonzero algebraic integer \(u\in K\) satisfies
\[
                       \mathbb E_\sigma\log|\sigma u|\ge0.     \tag{4}
\]
The product of its images is up to sign a positive integral power of the nonzero constant coefficient of its monic minimal polynomial.
For a unit \(u\) the mean is zero and \(\mathbb E_\sigma\log^+|\sigma u|=h(u)\).
We recall the unit case of [Kronecker's theorem as recorded in Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
If all images have modulus one, all positive powers have bounded degree and their monic minimal polynomials have coefficients bounded by the binomial coefficients in those degrees.
There are only finitely many possible powers, so \(u\) is torsion.

For any \(z\ne0\) the root formula bounds \(m(z)\) below by the logarithms of both the leading coefficient and the absolute constant coefficient of \(p_z\).
Thus \(m(z)<\log 2\) forces \(z\) to be a unit.
For a unit the sum of the positive logarithms over its distinct conjugates equals the sum of the absolute values of the negative ones, and each sum is \(m(z)\).
In particular \(\big|\log|\sigma z|\big|\le m(z)\) at each embedding.
Hence (3) implies (2) with \(\delta=\min(\log 2,\eta_0)\).

Suppose (3) fails and take a sequence of solutions in units with \(\eta\to0\) and some nontorsion coordinate in every tuple.
Each embedding gives a solution of (1) with the same rational function since \(R\) has rational coefficients.
In formulas at one embedding we write \(z_i\) for the corresponding complex images.
We pass to a subsequence with \(n\to\infty\) or with \(n\) fixed.

<a id="factors"></a>
## Logarithmic coefficients uniform in the number of factors

At \(0,1/(10s),1/(5s)\) the values of \(B_s\) are
\[
            -1,\qquad 1/5+1/(1000s^3),\qquad -3/5+1/(125s^3).
\]
There are two roots \(a,b\) with \(0<a<1/(10s)<b<1/(5s)\).
The remaining root is \(1/(ab)>1\) by the root product.
Write \(a_\ell,b_\ell\) for these choices at \(s_\ell\), put \(q_\ell=a_\ell b_\ell\) and set
\[
 Q=\max_\ell b_\ell,\qquad
 c_j=\sum_\ell(a_\ell^j+b_\ell^j-q_\ell^j),\qquad
 W_j=\sum_\ell(a_\ell^j+b_\ell^j+q_\ell^j)\quad(j\ge1).
\]
We have \(0<Q<1/5\) and
\[
 \begin{gathered}
 Q^j\le\sum_\ell b_\ell^j\le c_j\le(3/10)Q^{j-1},
 \qquad W_j\le3c_j,\\
 c_{j+t}\le 2Q^t c_j,\qquad W_{j+t}\le Q^t W_j\quad(t\in\mathbb Z_{\ge0}).
 \end{gathered}     \tag{5}
\]
Here \(q_\ell<a_\ell<b_\ell\) and \(\sum_\ell(a_\ell+b_\ell)\le3/10\).
For the first shift bound use \(\sum_\ell(a_\ell^j+b_\ell^j)\le2\sum_\ell b_\ell^j\).

Writing \(U_q(T)=(T-q)/(1-qT)\), each cubic quotient equals \(U_{a_\ell}U_{b_\ell}/U_{q_\ell}\).
The factors have all their zeros and poles off the unit circle.
Substituting \(U_q(T)=T(1-q/T)/(1-qT)\) and using the series of \(\log(1-X)\) at zero gives, for \(Q<|T|<Q^{-1}\),
\[
 R(T)=T\exp\left(\sum_{j\ge1}\frac{c_j}{j}(T^j-T^{-j})\right).     \tag{6}
\]
The sums converge absolutely on compact subannuli by (5).
In particular \(R(1)=1\) and \(R(T)R(1/T)=1\).
The positive first coefficient in (6) also ensures that \(R\) is nonmonomial.

<a id="radial"></a>
## A restriction on the exponent

Put \(D=\prod_i z_i\), \(k=L-n\) and \(\gamma=\epsilon/D\).
Multiplication of (1) gives \(D^L=\epsilon^n\), so \(D,\gamma\) are roots of unity.
For \(u_i=\log|z_i|\) we have \(\sum_i u_i=0\) at every embedding.
Use one embedding with some \(u_i\ne0\), which exists by the nontorsion hypothesis.
For \(|u|\le2\eta\), differentiation of (6) gives
\[
 \left|\frac{d}{du}\log|R(e^{u+i\theta})|-1\right|
 \le2\sum_{j\ge1}c_j e^{2j\eta}
 \le\frac{(3/5)e^{2\eta}}{1-Qe^{2\eta}}<4/5
\]
eventually, since the limiting upper bound is \(3/4\).
The log modulus is zero at \(u=0\).
Choose \(i\) with largest \(u_i>0\).
Integrating up to \(u_i-u_j\) and summing in (1) gives
\[
       |Lu_i-nu_i|\le(4/5)\sum_j(u_i-u_j)=(4/5)nu_i,\qquad
                          |k|\le 4n/5.     \tag{7}
\]
This bound on the common integer applies at all embeddings.

At any one of them define
\[
 \begin{aligned}
 P(Z)&=\prod_i(1-Z/z_i)=\sum_{j=0}^n P_j Z^j,\qquad
 A(Z)=\prod_i(1-z_i Z)=\sum_{j=0}^n A_j Z^j,\\
 H(Z)&=\sum_{j\ge1}\frac{c_j}{j}
       \left(Z^{-j}\sum_i z_i^j-Z^j\sum_i z_i^{-j}\right),\qquad
 F(Z)=Z^k\exp H(Z)-\gamma .
 \end{aligned}     \tag{8}
\]
The series is holomorphic for \(\big|\log|Z|\big|<\log(1/Q)-\eta\).
On this annulus \(\prod_iR(Z/z_i)=Z^n e^{-H(Z)}/D\).
Thus (1) gives \(F(z_i)=0\) for every \(i\) on the tail of the sequence.
The distinctness assumption makes \(F/P\) holomorphic throughout the annulus.

<a id="energy"></a>
## Angular estimates for a growing list

Assume first that \(n\to\infty\).
We need simultaneous estimates on the whole list at a proportion tending to one of the embeddings of \(K\).
The coordinates may belong to different conjugacy classes.
We adapt the [reflected points in C904 v271, proof of (3)](Yin_C_G0904_v271.md#phases), giving the argument for this list.

Put \(M_i=\max(1,|z_i|)\), \(w_i=z_i/M_i^2\) and \(\rho=1-1/n\) for \(n\ge2\).
At each embedding,
\[
 \mathcal E=\sum_{j\ge1}\frac{\rho^j}{j}
                  \left|\frac1n\sum_i w_i^j\right|^2
       =-\frac1{n^2}\sum_{i,l}\log|1-\rho w_i\overline{w_l}|.
\]
This follows by absolute convergence.
For \(i\ne l\),
\[
 |1-\rho w_i\overline{w_l}|
 \ge\sqrt{\rho}\,|1-w_i\overline{w_l}|
 \ge\sqrt{\rho}\,\frac{|z_i-z_l|}{M_i M_l}.
\]
The first inequality follows by squaring and subtracting, leaving \((1-\rho)(1-\rho|w_iw_l|^2)\).
For the second, substitution gives equality when the original moduli are on opposite sides of one.
For two moduli at most one use \(|1-u\overline v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\).
For two moduli above one apply the same identity after reflection, using \(|w_i-w_l|=|z_i-z_l|/(M_i M_l)\).

Each \(z_i-z_l\) for \(i\ne l\) is a nonzero algebraic integer, so (4) applies before summing the off-diagonal terms.
For \(i=l\) use \(1-\rho|w_i|^2\ge 1/n\).
We get
\[
  \mathbb E_\sigma\mathcal E
       \le \Delta=\frac{\log n}{n}+2\eta-\tfrac12\log\rho=o(1).
\]
Call an embedding selected if \(\mathcal E\le\sqrt{\Delta}\).
The omitted proportion is at most \(\sqrt{\Delta}\).
All subsequent \(o(n)\) estimates on the selected embeddings are uniform on that set.
For each fixed \(j\ge1\) the means of \(w_i^j\) tend uniformly to zero there.
Changing \(w_i^j\) to \(z_i^j\) or \(\overline{w_i}^j\) to \(z_i^{-j}\) costs \(o(1)\) per term since \(\eta\to0\).
Thus the two sums in (8) are \(o(n)\) for fixed \(j\).

For every fixed \(0<r_0<1\), the logarithms of \(P,A\) defined by the series of their individual factors and zero at the origin satisfy
\[
   \sup_{|Z|\le r_0} (|\log P(Z)|+|\log A(Z)|)=o(n).
\]
Indeed the \(j\)-th summands divided by \(n\) tend to zero and are bounded by \((r_0 e^\eta)^j/j\) for each logarithm.
The identity \(P(Z)=P_n Z^n A(1/Z)\), with \(P_n=(-1)^n/D\) of modulus one, therefore gives for every fixed \(u_0>0\), uniformly in \(u\ge u_0\),
\[
 \log|P(Z)|=
 \begin{cases}
 o(n) & (|Z|=e^{-u}),\\
 nu+o(n) & (|Z|=e^u).
 \end{cases}     \tag{9}
\]
The maximum modulus bound on the outer circle for arbitrarily small fixed \(u>0\) gives \(\sup_{|Z|=1}|P(Z)|\le e^{o(n)}\).
The reversal identity gives the same bound for \(A\) on the circle, and circle integration gives it for all coefficients of both polynomials.
Finally \(\sup_{\big|\log|Z|\big|\le 1/2}|H(Z)|=o(n)\) by the fixed power sums, (5) and the geometric majorant from \(Qe^{1/2+\eta}<1\).

<a id="winding"></a>
## The first annulus forces exact winding and a fixed product

We use logarithmic interpolation of the maximum modulus between two circles.
The attribution of the three circles theorem to Hadamard is recorded in [MRV07, report A502, Theorem 1.1, printed p. 3](../audits/literature/MRV07/readme.md#circles).
The needed inequality follows directly for a function holomorphic on a neighborhood of the closed annulus.
If the two positive boundary suprema have logarithms lying on the line \(v\mapsto av+b\) in \(v=\log|Z|\), apply the maximum modulus principle to \(Z^{-m}f(Z)^N\) with integers \(m,N\), \(N>0\), and \(m/N\to a\).
Taking logarithms, dividing by \(N\) and passing to the limit gives the bound \(av+b\) at each intermediate radius.
A zero boundary supremum forces the function to vanish identically.

Take \(u=1/2\).
By (8) and (9) the upper bounds for \(\log|F/P|\) at radii \(e^{-u},e^u\) on selected embeddings are respectively
\[
            u\max(-k,0)+o(n),\qquad -nu+u\max(k,0)+o(n).
\]
Interpolation and the upper bound for \(P\) on the circle give
\[
 \sup_{|Z|=1}|Z^k e^{H(Z)}-\gamma|
            \le \exp\big(-u(n-|k|)/2+o(n)\big)\le e^{-\kappa n}     \tag{10}
\]
for some absolute \(\kappa>0\) by (7).
For large \(n\) the curve \(Z^k e^{H(Z)}\) on the unit circle lies in a disk about \(\gamma\) missing the origin.
Its winding number about zero is therefore zero.
The exponential has the single-valued logarithm \(H\), so the winding number is \(k\) and \(L=n\).

The logarithm of \(e^H/\gamma\) obtained from its series at one has modulus at most \(2e^{-\kappa n}\) on the circle.
Its difference from \(H\) is constant there since the exponential of the difference is constant and the circle is connected.
The mean of \(H\) is zero by (8), hence \(\sup_{|Z|=1}|H|\le4e^{-\kappa n}\) and \(|1-\gamma|\ll e^{-\kappa n}\).
As \(1-\gamma\) is an algebraic integer bounded by two at every embedding, (4) and the selected proportion force \(\gamma=1\) eventually.
In particular \(D=\epsilon\).

Interpolating the bound for \(H\) on the circle with its \(o(n)\) bounds on the two boundary circles shows that \(H\) tends uniformly to zero for \(\big|\log|Z|\big|\le1/4\) on the selected embeddings.
Since \(e^{H(z_i)}=1\) there and \(\eta\to0\), we have \(H(z_i)=0\) for every \(i\).
Thus \(H/P\) itself is holomorphic throughout the annulus in (8) on each selected embedding.

<a id="moments"></a>
## Vanishing at both ends of the coefficient list

Put \(\lambda=\log(1/Q)\ge\log5\) and \(t=9\lambda/10\).
This choice allows \(\lambda\to\infty\).
The circles of radii \(e^{\pm t}\) lie strictly in the annulus in (8) eventually, since \(\lambda-t\ge(\log5)/10\).
There \(Qe^{t+\eta}\le5^{-1/10}e^\eta\) is bounded away from one and (5) gives
\[
 |H|\le 2n\sum_{j\ge1}c_j e^{(t+\eta)j}/j\ll ne^t .
\]
Apply (9) at both radii, interpolate \(H/P\) and multiply by \(P\) on the unit circle.
We obtain
\[
                   \sup_{|Z|=1}|H|\le Cne^{t-nt/2+o(n)}.
\]
Reading the coefficients in (8) and using \(c_j\ge Q^j\) now gives for all \(1\le j\le 2n/5\)
\[
 \left|\sum_i z_i^{\pm j}\right|
       \le Cn^2\exp\big((9/10-n/20)\lambda+o(n)\big).
\]
This is exponentially small in \(n\), uniformly even when \(Q\to0\).
The sums are algebraic integers since the coordinates are units.
At all other embeddings their moduli are at most \(ne^{j\eta}=\exp(o(n))\).
For each sign and index the same selected proportion works, so (4) forces every one of these sums to vanish for all sufficiently large \(n\).
The series of \(\log P,\log A\) at zero give \(P_j=A_j=0\) for \(1\le j\le2n/5\) by exponentiating.

Write \(c=P_n=(-1)^n/D\in\{1,-1\}\).
Then \(A_j=cP_{n-j}\).
If \(P=1+cZ^n\) all coordinates are torsion.
Otherwise let \(r\) be the smallest distance from either end of a nonzero intermediate coefficient of \(P\).
We have
\[
  2n/5<r\le n/2,\qquad
  P(Z)=1+\sum_{j=r}^{n-r}P_jZ^j+cZ^n .     \tag{11}
\]
We may arrange \(P_r\ne0\) by inverting the entire list.
Indeed (1) is preserved by inversion with the same sign, \(P,A\) interchange and \(D^{-1}=D\).
The angular energy is unchanged since \(w_i\) is conjugated.
The new \(H(Z)\) is the old \(-H(1/Z)\), so it vanishes at the new roots on the same selected embeddings.

<a id="middle"></a>
## Comparing the two Laurent coefficients

Fix a selected embedding and take \(\tau=1/4\).
On the circles \(|Z|=e^{\pm\tau}\), (8) gives
\[
 H(Z)=\sum_{\ell=1}^g\big(J(a_\ell,Z)+J(b_\ell,Z)-J(q_\ell,Z)\big),
 \qquad J(q,Z)=\log P(qZ)-\log A(q/Z).     \tag{12}
\]
The logarithms are the series used in (9).
For \(0<q\le Q\), throughout \(|V|\le q e^\tau\), (11) and the coefficient bounds give
\[
          |P(V)-1|+|A(V)-1|\le e^{o(n)}(q e^\tau)^r.
\]
The geometric tail is uniform since \(Q e^\tau\le e^{1/4}/5\).
The right side is exponentially small, so the logarithms chosen at zero agree throughout that disk with the series in \(P(V)-1,A(V)-1\).
The errors after the linear terms are bounded by a constant times the squares of the respective deviations.
Thus on both circles
\[
 \begin{aligned}
 H(Z)&=J_0(Z)+\mathcal R(Z),\qquad
 J_0(Z)=\sum_{j=r}^n c_j(P_jZ^j-A_jZ^{-j}),\\
 |\mathcal R(Z)|&\le e^{o(n)+2r\tau}W_{2r}
                   \le 3e^{o(n)+2r\tau}Q^r c_r .
 \end{aligned}     \tag{13}
\]
In particular the bound is relative to \(c_r\) even if this coefficient is very small.

The integrals of \(Z^{n-r}H(Z)/P(Z)\) against \(dZ/(2\pi iZ)\) on the two positively oriented circles agree by holomorphy on the intervening annulus.
By (9) the factor \(Z^{n-r}/P(Z)\) has modulus at most \(e^{-r\tau+o(n)}\) on both, since \(n-r\ge r\).
Each integral of the error is therefore bounded in modulus by \(3e^{o(n)+r\tau}Q^r c_r\).

For \(J_0\) the inner integral is the constant coefficient in the expansion about zero and the outer integral is the constant coefficient in the expansion at infinity.
These expansions converge on the corresponding circles since \(\eta<\tau\).
At zero, \(1/P\) starts with \(1-P_r Z^r\) through degree \(r\).
Only the terms \(-c_j A_j Z^{-j}\) with \(j=n-r,n\) can contribute after multiplication by \(Z^{n-r}/P\).
The inner coefficient is
\[
                  -c_{n-r}A_{n-r}+c_n A_nP_r
                     =-cP_r(c_{n-r}-c_n).
\]
At infinity use \(Z^{n-r}/P(Z)=c Z^{-r}/A(1/Z)\).
Only the positive powers of \(J_0\) can contribute.
The coefficients of \(1/A(V)\) in degrees \(1,\ldots,n-r\) are \(-A_j\), since \(2r>n-r\).
Among the indices in \([r,n-r]\), only \(j=r\) contributes because \(n-2r<r\).
The index \(n\) also contributes, so the outer coefficient is
\[
                  c c_r P_r-c c_n P_n A_{n-r}
                     =cP_r(c_r-c_n).
\]
Subtracting yields
\[
          |P_r|\,|c_r+c_{n-r}-2c_n|
                   \le 6e^{o(n)+r\tau}Q^r c_r .     \tag{14}
\]
By (5), \(2c_n\le4Q^{n-r}c_r\), so the second factor on the left is at least \(c_r/2\) eventually.
Since \(Q e^\tau\le e^{1/4}/5\) and \(r>2n/5\), the nonzero algebraic integer \(P_r\) is exponentially small in \(n\) on the selected embeddings.
At every embedding the elementary symmetric sum defining it has modulus at most \(2^ne^{n\eta}\).
The omitted proportion is \(o(1)\), so (4) gives a contradiction.
This finishes the case \(n\to\infty\).

<a id="characters"></a>
## Fixed numbers of coordinates and characters of the torus

Now keep \(n\) fixed, still allowing arbitrary \(g\) and \(s_\ell\).
By (7) we can fix \(L,\epsilon\) along a subsequence.
Since \(D^L=\epsilon^n\), we may also fix the value of \(D\) in the original tuples.
For each \(m\in\mathbb Z^n\) put \(z^m=\prod_i z_i^{m_i}\).
By successively taking subsequences and then a diagonal subsequence, for each fixed \(m\) we have one of two alternatives.
Either \(z^m\) is eventually a fixed root of unity or its degree over \(\mathbb Q\) tends to infinity.
Indeed it is a unit with every absolute logarithmic modulus at most \(\eta\sum_i|m_i|\).
On a subsequence of bounded degree its minimal polynomials therefore range through a finite set by the coefficient bound in the [unit reduction](#units).
A constant value on a further subsequence must be torsion.

Let \(\Lambda\) consist of the exponents in the first alternative.
It is a subgroup by multiplication and inversion of the eventual constants.
It is saturated, since a fixed positive power equal to a fixed root of unity bounds the degree, and the dichotomy applies to the element itself.
Thus \(\Lambda=(\mathbb Q\Lambda)\cap\mathbb Z^n\) by clearing denominators.
It contains \((1,\ldots,1)\) and is proper, since otherwise all \(n\) coordinates would eventually be torsion.

Group indices \(i,l\) together when \(e_i-e_l\in\Lambda\), where \(e_i\) are the coordinate vectors.
Choose a nonzero \(v\in\mathbb Z^n\) orthogonal to \(\Lambda\) with \(v_i\ne v_l\) for distinct groups.
For each such pair equality cuts out a proper subspace of the rational orthogonal complement by saturation.
A finite union of proper linear subspaces cannot fill this complement, as the product of their nonzero defining linear forms is a nonzero polynomial over the infinite field \(\mathbb Q\).
Clear denominators after making the choice.
We have \(\sum_i v_i=0\), so there are at least two groups.
Within each group \(C\) the ratios to a fixed representative are eventually fixed roots of unity \(\xi_i\), with \(\xi_i=1\) at that representative.

For each embedding write \(x_i=\sigma z_i/|\sigma z_i|\), with \(\sigma\) explicit here.
For \(m\notin\Lambda\), apply [C904 v271, (3)](Yin_C_G0904_v271.md#phases) under its [selected decision](Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) with base \(\mathbb Q\) and element \(z^m\).
Its degree \(d_m\) tends to infinity and its height is at most \(\eta\sum_i|m_i|\).
The embedding count in the [unit reduction](#units) gives
\[
     |\mathbb E_\sigma x^m|^2
       \le 6h(z^m)+3\log(2d_m)/d_m\longrightarrow0.     \tag{15}
\]
For \(m\in\Lambda\) the character \(x^m\) is unchanged by replacing \(x\) by \(x w^v=(x_i w^{v_i})_i\), \(w\in\mathbb T\).
Hence for any uniform limit \(f\) of trigonometric polynomials on \(\mathbb T^n\),
\[
 \sup_{w\in\mathbb T}
 \big|\mathbb E_\sigma f(x w^v)-\mathbb E_\sigma f(x)\big|\to0.     \tag{16}
\]
For a single character the change in the mean has modulus at most twice the modulus of that mean, and uniform approximation controls both errors.

<a id="rotation"></a>
## Passing the equations to an entire circle

If \(f\) in (16) is nonnegative and tends to zero on the phase tuples uniformly over the embeddings, we can find a limit point \(y\in\mathbb T^n\) of such tuples with
\[
                            f(y w^v)=0\quad(w\in\mathbb T).     \tag{17}
\]
Indeed integrate (16) over \(w\) with Haar probability measure.
Some embedding at each index has circle integral no larger than the mean, so along a subsequence its phase tuple converges to \(y\) with circle integral zero by continuity.
Nonnegativity and continuity give (17).
The within-group ratios of \(y\) are images of the fixed \(\xi_i\) under a common embedding on the field of these roots of unity, since there are finitely many such images.
In particular, for a group \(C\) and an integer \(j\ge1\),
\[
                \sum_{l\in C}y_l^j=0
                   \quad\Longleftrightarrow\quad
                \sum_{l\in C}\xi_l^j=0 .     \tag{18}
\]

Pass to a further subsequence with \(Q\to Q_*\) and \(c_j\to c_j^*\) for every fixed \(j\), using (5).
For \(X\in(\mathbb C^\times)^n\) and \(x\in\mathbb T^n\) put
\[
 V_{i,j}(X)=\sum_{l=1}^n
            \big((X_l/X_i)^j-(X_i/X_l)^j\big),\qquad
 H_i^*(x)=\sum_{j\ge1}\frac{c_j^*}{j}V_{i,j}(x)\quad(x\in\mathbb T^n).
\]
Write \(H_\sigma\) for (8) formed with the whole list \(\sigma z\).
Then \(H_\sigma(\sigma z_i)=\sum_{j\ge1}(c_j/j)V_{i,j}(\sigma z)\).
It differs from \(H_i^*(x)\) by \(o(1)\) uniformly over the embeddings.
For fixed \(j\) use the bound \(\eta\) for the radial changes and convergence of \(c_j\).
The tails are uniformly small by (5) and \(|V_{i,j}(\sigma z)|\le 2n e^{2j\eta}\).

The value of \(\gamma\) at any embedding has order dividing \(2L\).
Thus the function
\[
          f(x)=\sum_i\left|(x_i^k\exp H_i^*(x))^{2L}-1\right|^2
\]
tends uniformly to zero on the phase tuples by (8).
It is a uniform limit of trigonometric polynomials by truncating the series for \(H_i^*\) and the exponential on bounded sets.
Apply (17).
For each \(i\), \((y_i w^{v_i})^k\exp H_i^*(y w^v)\) is continuous and lies in a fixed finite set of roots of unity, hence is constant.
Its winding number is \(kv_i\), as the exponential has a continuous logarithm.
Some \(v_i\ne0\), so \(k=0\).
It follows by connectedness that each \(H_i^*(y w^v)\) itself is constant.

<a id="frequency"></a>
## The first surviving harmonic, including the limit of pure winding

Suppose first that \(Q_*>0\).
Then \(c_j^*\ge Q_*^j>0\) for every \(j\).
Choose \(i\) with largest \(v_i\) and put \(d_l=v_i-v_l\).
For a common positive multiple \(N\) of all positive \(d_l\), the coefficient of \(w^{-N}\) in \(H_i^*(y w^v)\) equals
\[
           \sum_{l:\ d_l>0}\frac{c_{N/d_l}^*}{N/d_l}
                                      (y_l/y_i)^{N/d_l}.     \tag{19}
\]
Only the first term of each difference defining \(V_{i,j}\) can contribute.
There is a choice of \(N\) for which all phases in (19) have positive real part.
Indeed fix one common multiple \(M\) and form the vector with entries \((y_l/y_i)^{M/d_l}\) for \(d_l>0\).
Partition the product of circles into finitely many boxes of angular side length less than \(\pi/2\).
Two distinct nonnegative exponents give powers of this vector in the same box, so their positive difference times \(M\) works.
Equation (19) then has strictly positive real part, contrary to constancy.

It remains to consider \(Q_*=0\).
Let \(h_0\ge1\) be the least integer for which \(\sum_{l\in C}\xi_l^{h_0}\ne0\) in at least one group \(C\).
A common multiple of the orders of the ratios works.
For \(1\le j<h_0\), both sums of \(j\)-th and of inverse \(j\)-th powers vanish in every group, since the ratios are roots of unity and the two ratio sums are complex conjugates.
These cancellations hold exactly on the original tuples eventually and at all embeddings.
They also hold on the entire circle in (17) by (18).
In particular \(V_{i,j}\) vanishes there for all \(i\) and \(j<h_0\).

For every limit point \(y\) obtained in (17), some \(V_{i,h_0}(y w^v)\) is nonconstant.
Indeed choose a group \(C\) with nonzero sum in (18) at \(h_0\), and choose \(i\) in an extreme group of the \(v_l\) different from \(C\).
Write \(v_C\) for the common exponent in \(C\).
At frequency \(h_0(v_C-v_i)\ne0\) only the first terms from \(C\) contribute since \(v_i\) is extreme and the groups have distinct exponents.
Their coefficient is \(y_i^{-h_0}\sum_{l\in C}y_l^{h_0}\ne0\).

By (5) all \(c_j^*\) with \(j>h_0\) vanish.
If \(c_{h_0}^*>0\) then \(H_i^*(y w^v)=(c_{h_0}^*/h_0)V_{i,h_0}(y w^v)\) is nonconstant for this \(i\), a contradiction.
Suppose \(c_{h_0}\to0\).
For every \(i\), uniformly at all embeddings,
\[
   \frac{h_0}{c_{h_0}}H_\sigma(\sigma z_i)
                    =V_{i,h_0}(\sigma z)+O_{n,h_0}(Q).     \tag{20}
\]
Indeed the absolute tail after division is at most
\(4n e^{2h_0\eta}\sum_{t\ge1}(Qe^{2\eta})^t\) by (5).
The logarithms \(H_\sigma(\sigma z_i)\) therefore tend uniformly to zero.
As \(k=0\) and \(\exp H_\sigma(\sigma z_i)\) is a \(2L\)-th root of unity with \(L\) fixed, the exponentials equal one eventually and the logarithms are zero.
Equation (20) implies \(V_{i,h_0}(x)\to0\) uniformly on the phase tuples, since the radial errors at fixed \(h_0\) tend to zero.
Applying (17) anew to \(\sum_i|V_{i,h_0}(x)|^2\) produces a circle on which all these polynomials vanish.
The same nonconstancy argument applies to its limit point, a contradiction.
This completes the proof of (3) and hence of (2).

<a id="examples"></a>
## Torsion solutions and a positive example

If \(n\) is odd, take all \(n\)-th roots of unity with \(L=n\) and \(\epsilon=1\).
Every row in (1) runs through the same roots of unity, and inverse pairs cancel with \(R(1)=1\).
Thus the nontorsion hypothesis is necessary.

For \(n=2,\ g=s_1=1,\ L=4,\ \epsilon=-1\), put \(z_1=x,\ z_2=x^{-1}\).
The second equation follows from the first by inversion.
The first reduces to
\[
       x^4 B_1^*(x^2)+B_1(x^2)
             =-x^{10}+22x^8-99x^6-99x^4+22x^2-1=0.
\]
At \(1\) and \(\sqrt{10}\) the values are \(-156\) and \(11319\) respectively.
The roots of \(B_1\) and \(B_1^*\) are disjoint since \(ab<a<b<1<1/b<1/a<1/(ab)\).
Thus a real root \(1<x<\sqrt{10}\) gives finite nonzero values of \(R\) in both equations.
The polynomial has unit leading and constant coefficients, so \(x\) is a unit with positive total measure.

A torsion coordinate can also occur alongside nontorsion ones.
Take \(g=s_1=1,\ n=3,\ L=6,\ \epsilon=1\) and \((1,x,x^{-1})\).
The row at one holds by reciprocal cancellation and the other two rows are equivalent to
\[
             x^6B_1^*(x)B_1^*(x^2)-B_1(x)B_1(x^2)=0
\]
when the ratios give finite nonzero values.
At \(x=2\) the left side is \(64\cdot119\cdot111-349\cdot1449>0\).
At \(x=\sqrt{10}\) it is negative since \(B_1^*(10)=201\), \(B_1^*(\sqrt{10})=221-110\sqrt{10}<0\) and \(B_1<0\) on \([2,10]\).
The last sign follows from \(B_1(T)\le-90T^2+22T-1\) there.
At a root \(2<x<\sqrt{10}\), both numerator factors are nonzero and the equation ensures both denominator factors are nonzero as well.
The leading and constant coefficients are \(1,-1\), so this gives a solution in units with \(m(1)=0<m(x)\).

<a id="limits"></a>
## What projection to one coordinate leaves open

The bound in (2) is on the maximum over a simultaneous solution.
If every coordinate belongs to one conjugate orbit, each has that same total measure.
More generally, any nonzero integer polynomial containing all the coordinates as roots has measure at least this maximum.
Each primitive minimal polynomial divides it over the rationals and hence over the integers.
Indeed write the rational quotient as a rational scalar times a primitive integer polynomial.
The product of two primitive integer polynomials is primitive by reduction modulo each prime, so the scalar must be integral.
The root formula gives additivity and nonnegativity on the integral factors.
The argument uses integrality of all coordinates and their inverses only after the reduction to small measures.
It gives no general integrality assertion for solutions of (1).

If a designated nontorsion coordinate had measure tending to zero, some other coordinate would have measure at least \(\delta\) in each sufficiently late tuple.
The estimate on \(\eta\) needed even for (7) would then be missing.
In particular the argument supplies no gap for an arbitrary positive factor of a polynomial obtained by projecting the system to one coordinate.
Nor does it produce such a system from arbitrary small positive measures.
The uniform bounds in (5) use the fixed separation of the parameters \(a_\ell,b_\ell,q_\ell\) from the unit circle.
When poles approach the unit circle the derivative estimate and the width available for (10) both require new control.

## Assessment history

### Decision uniform-bound-for-the-largest-coordinate

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:56 |
| status | proved |
| reason | I accept (2) and (3) after R3411 and R3416. In growing arity the first annulus forces zero winding of the normalized expression and fixes the product. A second annulus gives vanishing of the outer power sums by integrality over all embeddings. Comparing two Laurent coefficients then excludes the first nonzero inner coefficient. At bounded arity the character argument also covers the limit of pure winding through its first surviving harmonic. These arguments use the specific rational functions and distinct coordinates in (1). They control the maximum over the tuple. An individual coordinate receives the same bound when the selected coordinates are conjugates, which does not settle the general projection question. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1037 v1](#statement) | A uniform positive lower bound for the largest total measure, and for the largest radial displacement in the unit case, for the displayed ratio equations. |
| argument | [Units](#units) | Reduction and norm inequality. |
| argument | [Logarithms](#factors) | Uniformity in the number of factors. |
| argument | [Exponent](#radial) | Bound on the residual winding. |
| argument | [Angular energy](#energy) | Choice of embeddings and bounds for the polynomial. |
| argument | [Winding](#winding) | Exact exponent and product. |
| argument | [Outer coefficients](#moments) | Vanishing from the two circles. |
| argument | [Middle coefficients](#middle) | Comparison divided by the first nonzero weight. |
| argument | [Characters](#characters) | Bounded arity. |
| argument | [Rotations](#rotation) | Identities along connected circles. |
| argument | [First harmonic](#frequency) | Finite and limiting interactions. |
| argument | [Examples](#examples) | Torsion and nontorsion cases. |
| argument | [Scope](#limits) | Projection to one coordinate. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#phases) | Reflected point argument and distribution for a fixed character. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Extension of embeddings. |
| support | [MRV07](../audits/literature/MRV07/readme.md#circles) | Attribution of logarithmic interpolation, proved locally. |
| review | [R3411](../audits/reviews/Yin_R_G3411_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3416](../audits/reviews/Yin_R_G3416_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-bound-for-the-largest-coordinate)
