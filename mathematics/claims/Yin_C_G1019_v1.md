---
author: Yin
---

# A uniform Mahler measure gap for fixed points of polynomial compositions

<a id="origin"></a>
## Recovering the critical fibers after subtracting the variable

I proposed this construction as a strategy delegate for Sheng Yin on 31 December 2026 UTC and began preparing this proof draft at 2026-12-31T12:22 UTC as the assigned proof developer.
The coordinating researcher selected the [fixed point equation in S83](../strategies/Yin_S_G0083.md#mechanism) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
For a complete inverse image the [argument of C345 v952](Yin_C_G0345_v952.md#statement) separates the factors according to the roots of the outer polynomial.
Subtracting the variable destroys this factorization.
We instead study all constant levels of the composition and bound the contribution from repeated roots uniformly in the level.
The critical points of the outer polynomial then determine where the image of the circle under the inner polynomial can concentrate.

<a id="statement"></a>
## The gap and the restriction on a record

Use natural logarithms and the [Haar probability normalization of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(d\omega\) for probability arclength on \(\mathbb T\).
For \(P(z)=a\prod_j(z-\alpha_j)\ne0\) the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) gives
\[
 m(P)=\int_{\mathbb T}\log|P|\,d\omega
      =\log|a|+\sum_j\log^+|\alpha_j|.
\]
We use the derivation from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including its treatment of boundary zeros.
All root lists count multiplicity unless specified otherwise.
Put \(x=x(z)=z+z^{-1}\) and use the [reciprocal lift of C345 v952](Yin_C_G0345_v952.md#statement)
\[
 Q^\sharp(z)=z^{\deg Q}Q(x),\qquad
 \rho(a)=m(z^2-az+1).
\]
The two roots over \(a\) are reciprocal.
Thus \(\rho(a)\) is the logarithm of the larger modulus and vanishes exactly for \(a\in[-2,2]\).

**Fixed points.**
There is an absolute \(\delta>0\) such that for every pair of monic \(S,U\in\mathbb Z[X]\) of degrees \(s,n\ge2\),
\[
 \boxed{\qquad m\big((S\circ U-X)^\sharp\big)\in\{0\}\cup[\delta,\infty).\qquad}
\]
The bound is for the complete polynomial with both degrees and all coefficients allowed to vary.

**Strict records.**
Let \(P\) run through any sequence of [strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(m(P)\to0^+\).
Thus a monic record of degree \(d\) attains the least positive total logarithmic measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through degree \(d-1\).
Eventually \(P=Q^\sharp\) with \(Q\) monic integral.
For a polynomial \(Q\) of degree \(N\ge2\) and \(c\in\mathbb C\), let
\[
 e_c(a)=\operatorname{ord}_{X=a}(Q(X)+X-c),\qquad
 E_c(Q)=\sum_{a:\ e_c(a)\ge2}(e_c(a)-1)\rho(a),
\]
where the sum runs over distinct \(a\).
Then
\[
 \boxed{\qquad \sup_{c\in\mathbb C} E_c(Q)\longrightarrow0.\qquad}
\]
Moreover, eventually for every monic \(T\in\mathbb Z[X]\) with \(m(T^\sharp)=0\), including \(T=1\), the polynomial \(QT+X\) is indecomposable under composition over \(\mathbb C\).
Here a decomposition requires both degrees to be at least two.

<a id="circle"></a>
## A centered logarithmic derivative on the circle

First take any sequence of real monic \(Q\) of degrees \(N\to\infty\) with \(\mu=m(F)\to0\), where \(F=Q^\sharp\).
This part also allows \(\mu=0\).
Write
\[
 f=Q(x)=z^{-N}F,\quad D_c=x-c,\quad Y_c=f+D_c,\quad
 \partial=z\frac{d}{dz},\qquad
 L_c=\frac1N\left(\frac{\partial D_c}{D_c}-\frac{\partial f}{f}\right).
\]
The logarithmic derivatives are rational functions, with \(L_c(0)=1-1/N\).
For a nonzero rational function \(B\) put \(m_r(B)=\int\log|B(rz)|\,d\omega(z)\) and \(m(B)=m_1(B)\).
We write \(\log^\pm u=\max(0,\pm\log u)\) for \(u>0\), with \(\log^+0=0\) and \(\log^-0=+\infty\).
At zeros and poles on a circle the logarithmic integrals use the integrable singularities of the linear factors, after any common factors are canceled.
Pointwise estimates of quotients on the circle omit the finite exceptional sets.

We will use [C345 v902, (5)](Yin_C_G0345_v902.md#derivatives) in the form
\[
 \int\left|\frac{\partial B}{k B}\right|^{1/2}d\omega=O(1)
 \quad(0\ne B\in\mathbb C[z],\ \deg B\le k,\ k\ge1).
\]
A monomial shift of absolute exponent at most \(k\) adds a constant of modulus at most one to the normalized derivative.
In particular \(\partial D_c/D_c\) has bounded half moment by using \(zD_c=z^2-cz+1\), uniformly even when a pole approaches or lies on the circle.
The functions \(L_c\) have bounded half moments by applying the estimate also to \(F\) with \(k=2N\).

The sharper upper bound we need is
\[
                         m(L_c)\le O(N^{-1/4}) .                       \tag{1}
\]
Indeed \(F\) is monic reciprocal of degree \(2N\) with constant term one.
Write \(F=\prod_{j=1}^{2N}(1-\beta_j z)\), so the \(\beta_j\) also form the root list of \(F\), and put
\[
 H=-\frac{\partial f}{N f}
   =1-\frac{\partial F}{NF}
   =\frac1{2N}\sum_j\frac{1+\beta_jz}{1-\beta_jz}.
\]
Replace each \(\beta_j\) of modulus greater than one by \(1/\bar\beta_j\) in the last sum and call the result \(G\).
It is analytic with positive real part in the open disk and \(G(0)=1\).
At a point of the unit circle each changed summand becomes the negative of its complex conjugate.
As \(f(e^{i\theta})\) is real and \(d/d\theta=i\partial\), the boundary values of \(H\) are purely imaginary.
Hence \(|H|\le |G|\) there.
The centered formula for the numerator and denominator gives \(m(G)=0\), including possible boundary zeros and poles.

The analytic square root of \(1/G\) with value one at zero satisfies \(|1/G|^{1/2}\le\sqrt2\Re\sqrt{1/G}\) in the disk.
Integrating on smaller circles and passing to the boundary gives \(\int |1/G|^{1/2}\,d\omega\le\sqrt2\), as in the [positive real part estimate of C345 v902](Yin_C_G0345_v902.md#derivatives).
Indeed one may first truncate the nonnegative left side at any fixed height and use [bounded convergence on probabilities, Tao11, Theorem 1.4.49 and Remark 1.4.50](../audits/literature/Tao11/Yin_U001.md#bounded-convergence), then let that height increase.
Using \(\log(1+u)\ll u^{1/4}\) for \(u\ge0\), we obtain
\[
 m(L_c)\le m(G)+\int\log\left(1+\frac{|\partial D_c/D_c|}{N|G|}\right)d\omega
 \ll N^{-1/4}
       \left(\int|\partial D_c/D_c|^{1/2}d\omega
                      \int |1/G|^{1/2}d\omega\right)^{1/2}.
\]
This proves (1) with an absolute constant.

<a id="levels"></a>
## Counting repeated roots and controlling small values

Uniformly for \(c\in\mathbb C\) we have on the tail
\[
             E_c(Q)=O(1),\qquad \int\log^-|Y_c|\,d\omega=O(1).          \tag{2}
\]
At a nonzero finite point \(w\), the identity
\[
 N L_c=\frac{f\partial Y_c-Y_c\partial f}{D_cf}
\]
gives
\[
 \operatorname{ord}_w L_c
 \ge (\operatorname{ord}_wY_c-1)_+
       -\operatorname{ord}_w D_c-\operatorname{ord}_w f.
\]
Indeed differentiation lowers a positive order by at most one and the numerator is holomorphic there.
This lower bound retains the subtractions even when all three functions vanish at \(w\).
For a trace root \(a\ne\pm2\) of multiplicity \(e_c(a)\), each lift has that multiplicity in \(Y_c\).
If \(a\notin[-2,2]\), there is one interior lift with logarithmic depth \(\rho(a)\).
At \(a=\pm2\) the factor \(z^2-az+1\) is a square and the lift has multiplicity \(2e_c(a)\).
Both branch points and all other lifts on the circle have zero depth.

Write \(w_r(u)=\log(1/\max(r,|u|))\) for \(|u|<1\), \(0<r<1\).
The centered formula applied at radii one and \(r\) gives
\[
        m(L_c)-m_r(L_c)=
            \sum_{0<|u|<1}\operatorname{ord}_u(L_c)\,w_r(u).
\]
There is no term at zero.
This formula counts a zero or pole on the inner circle with weight \(\log(1/r)\).
The total subtracted weight from \(f\) is at most \(\mu\), since \(F(0)=1\).
The contribution subtracted for \(D_c\) is at most \(\log(1/r)\), since \(zD_c\) has at most one open disk root, necessarily simple.

All roots of \(F\) have moduli in \([e^{-\mu},e^\mu]\) by reciprocity.
Thus all roots of \(Q\) eventually have modulus at most three.
For \(|X|\ge6\) and \(N\ge2\), \(|Q(X)|\ge(|X|-3)^N>|X|\).
Every root of \(Q+X\) therefore lies in \(|X|<6\), as does every root of its derivative.
Indeed, on \(|X|\ge6\) the quotient \(X(Q'(X)+1)/(Q(X)+X)\) is a sum over the roots \(a\) of \(Q+X\) of terms \(1/(1-a/X)\), each with positive real part.
Every repeated root at any level is a root of this derivative.
Its lifts have modulus greater than \(1/10\) since \(|x(z)|\ge |z|^{-1}-|z|\) in the open disk.

Choose \(r\in[1/20,1/10]\) at distance at least \(1/50\) from the modulus of the possible open disk root of \(zD_c\).
On \(|z|=r\) we have \(|H-1|\le 2e^\mu r/(1-e^\mu r)<1/2\) eventually.
Also \(\partial D_c/D_c\) is bounded there by an absolute constant, using the two linear factors of \(zD_c\).
Thus \(m_r(L_c)\ge-O(1)\).
The preceding order calculation gives
\[
 m(L_c)\ge m_r(L_c)+E_c(Q)-\mu-\log(1/r).
\]
Together with (1) this proves the first assertion of (2) and gives \(m(L_c)\ge-O(1)\).
The half moment bound now yields \(\int\log^-|L_c|\,d\omega=O(1)\).

For the second assertion use
\[
 \frac{f}{Y_c}L_c=\frac1N\left(\frac{\partial D_c}{D_c}
                                       -\frac{\partial Y_c}{Y_c}\right).
\]
The right side has bounded half moment, using \(z^NY_c\) of degree \(2N\).
Its positive logarithmic integral and the negative logarithmic integral of \(L_c\) bound \(\int\log^+|f/Y_c|\,d\omega\).
The identity \(D_c/Y_c=1-f/Y_c\) gives the same bound up to \(\log2\) for \(D_c/Y_c\).
Each linear factor \(z-a\) has negative logarithmic integral at most \(\log2\), by subtracting its mean logarithm \(\log^+|a|\) from the upper bound \(\log2+\log^+|a|\) for its positive part.
Consequently
\[
 \int\log^-|Y_c|\,d\omega
 \le\int\log^+|D_c/Y_c|\,d\omega+\int\log^-|D_c|\,d\omega=O(1).
\]

<a id="inner"></a>
## The mean positive logarithm of the inner polynomial

Suppose the asserted gap fails and take monic integer maps of degrees \(s,n\ge2\) with
\[
           Q=S\circ U-X,\qquad N=sn,\qquad 0<\mu=m(F)\to0 .
\]
Then \(N\to\infty\), since for bounded degrees and measures the elementary symmetric functions bound every integer coefficient and leave only finitely many polynomials.
Put
\[
 V=U(x),\qquad R=S'/s,\qquad
 \Phi(t)=m\big((U-t)^\sharp\big)=\int\log|V-t|\,d\omega .
\]
In particular \(\Phi(t)\ge0\) for every complex \(t\), since the lift has constant term one.

At each distinct critical point \(t\) of \(S\) put \(k_t=\operatorname{ord}_t S'\).
If \(U(X)-t\) has a root \(a\) of order \(j\), then \(S(U(X))-S(t)\) has order \((k_t+1)j\) there.
Subtracting one leaves at least \(k_tj\).
Factoring the lift gives \(\Phi(t)=\sum_a \operatorname{ord}_a(U-t)\rho(a)\), summing over the distinct roots \(a\) of \(U-t\).
Different \(t\) have disjoint fibers.
It follows from (2) that
\[
 \sum_{\substack{S'(t)=0\\ S(t)=c}} k_t\Phi(t)\le E_c(Q),\qquad
 \max_{S'(t)=0}\Phi(t)=O(1),\qquad
 m(R(V))=\sum_{S'(t)=0}k_t\Phi(t)=O(s).                              \tag{3}
\]
The sums here use distinct critical points.
The last equality uses monicity of \(R\) and \(\sum_t k_t=s-1\).

We also need the singular integral
\[
                          \int\log^-|R(V)|\,d\omega=O(s).             \tag{4}
\]
Let \(\mathcal A\) be the set of real zeros of \(R R'\), of cardinality at most \(2s-3\).
For a real \(v\) with \(0<|R(v)|<1\), one can move from \(v\) to \(a\in\mathcal A\) along a real segment on which \(|R|\le |R(v)|\).
If \(v\in\mathcal A\) take \(a=v\).
Otherwise \(|R|\) is strictly monotone on the component of \(\mathbb R\setminus\mathcal A\) containing \(v\), and its decreasing direction ends at a finite endpoint because \(|R|\) tends to infinity at both ends of the line.
The whole segment lies in the union of the disks of radius one about the \(s-1\) complex roots of \(R\), since outside these disks the monic product has modulus at least one.
The sum of the lengths of their intersections with the real line is at most \(2(s-1)\).
Integrating \(S'=sR\) along the segment gives
\[
                      |S(v)-S(a)|\le 2s(s-1)|R(v)|.
\]
Thus almost everywhere on the circle
\[
 \log^-|R(V)|
 \le \log(2s^2)+\sum_{a\in\mathcal A}\log^-|S(V)-S(a)|.
\]
The bound also holds when \(|R(V)|\ge1\).
All zero sets omitted in this calculation are finite since \(U,S,R\) are nonconstant.
Each summand has integral bounded by the same absolute constant by (2), even when the endpoint depends on the input.
This proves (4).

Write \(J(B)=\int\log^+|B|\,d\omega\).
Equations (3) and (4) yield \(J(R(V))=O(s)\).
To pass to one translate of \(U\), for each critical point \(t\) put
\[
 A_t=z^n(V-t),\qquad B_t=-\frac{\partial(V-t)}{n(V-t)}
                     =1-\frac{\partial A_t}{n A_t}.
\]
The half moment estimate bounds \(J(B_t)\) uniformly.
Since \(B_t(0)=1\) and its disk poles come from \(A_t\), the centered formula gives \(m(B_t)\ge-\Phi(t)\).
Hence \(\int\log^-|B_t|\,d\omega=O(1)\) by (3).
Fix any critical point \(t_*\).
Cancellation of the common derivative gives \((V-t_*)/(V-t)=B_t/B_{t_*}\) as rational functions.
From
\[
 (s-1)\log|V-t_*|
   =\log|R(V)|+\sum_t k_t\log|B_t/B_{t_*}|
\]
we get \(J(V-t_*)=O(1)\) by integrating positive parts and dividing by \(s-1\).
As \(V\) is real on the circle, \(|\Im t_*|\) is bounded.
For an integer \(b\) nearest to \(\Re t_*\), replace \(U\) by \(U-b\) and \(S(Y)\) by \(S(Y+b)\).
This preserves \(Q\), monicity and all the estimates with the critical points translated accordingly.
In the new coordinates we have
\[
                              J(V)=O(1).                             \tag{5}
\]

<a id="tails"></a>
## Uniform bounds for small values and large values

Apply [C147 v199, (1)–(2)](Yin_C_G0147_v199.md#height) to \(A=z^n V=U^\sharp\) and \(1\), whose joint height is \(J(V)\) by \(|z|=1\) and is bounded by (5).
It gives \(A=B/C\) for nonzero integer polynomials with \(\ell(B),\ell(C)\le L\), where \(\ell\) is the sum of absolute coefficients and \(L\ge2\) is a fixed integer.
Since \(A(0)=1\), removing the common initial monomial gives \(B(0)=C(0)\ne0\).

For a nonzero Laurent polynomial \(W\) with at most \(K\ge2\) terms and circle supremum at least one we use
\[
 \omega\{|W|\le u\}\le C_* u^{1/(K-1)}
                      \qquad(0<u\le1).
\]
Indeed [BS13, Theorem 2.1, printed p. 556](../audits/literature/BS13/Yin_U001.md#bs13-u001) on \([0,2\pi]\) applies to \(W(e^{i\theta})\) with distinct purely imaginary frequencies.
For a sublevel set of positive relative measure \(p\) and \(k\ge2\) nonzero terms the measurable-set inequality gives \(1\le(C_*/p)^{k-1}u\).
The one-term case follows from constant modulus.
We use the checked statement of this Turán–Nazarov inequality at the cited scope, without a new inspection of its original proof.

The polynomial \(B-tz^n C\) has at most \(2L\) terms and constant coefficient \(B(0)\) of modulus at least one.
On \(|V-t|\le u\) its modulus is at most \(Lu\).
On \(|V|\ge1/u\) we have \(|C|\le Lu\), and \(C\) also has circle supremum at least one.
With a fixed \(\eta>0\), for instance \(1/(2L-1)\), we obtain
\[
 \sup_{t\in\mathbb C}\omega\{|V-t|\le u\}\ll u^\eta,\qquad
              \omega\{|V|\ge1/u\}\ll u^\eta\qquad(0<u\le1).            \tag{6}
\]
For \(Lu>1\) we used the trivial bound one.

We will use the following consequence of [C147 v198, (1)](Yin_C_G0147_v198.md#gap).
Among integer polynomials \(W\) with \(W(0)=1\) and a fixed upper bound on \(J(W)\), the positive measures are bounded away from zero.
Indeed \(m(W)\ge0\) gives \(\|\log|W|\|_1=2J(W)-m(W)\le2J(W)\).
For sufficiently small measure the cited result with denominator one expresses \(W\) as a finite product of integer powers of binomials \(1-z^j\), so \(m(W)=0\).

If \(s\) stayed bounded on a subsequence, \(C^sF\) would have a bounded number of terms.
In fact, writing \(S(Y)=\sum_{j=0}^s a_jY^j\) gives
\[
       C^s F=\sum_{j=0}^s a_j z^{N-nj}B^j C^{s-j}
                         -z^{N-1}(1+z^2)C^s .
\]
This nonzero integer polynomial has circle supremum at least one.
The preceding measurable-set bound integrated at \(u=e^{-v}\) over \(v>0\) gives \(\int\log^-|C^s F|\,d\omega=O(1)\) on that subsequence.
Since \(\log^-|F|\le\log^-|C^s F|+s\log^+|C|\), we get \(J(F)=\mu+O(1)\), contradicting the consequence just proved.
Therefore \(s\to\infty\).

<a id="moments"></a>
## The distribution of the lifted roots

We show that the empirical probability of the \(2N\) roots of \(F\), counting all repetitions, converges weakly to \(\omega\).
Weak convergence here means convergence against bounded continuous functions.
All the root probabilities on the tail are supported on a common compact annulus, and every limit is supported on \(\mathbb T\) by the modulus bounds above.
We use [Wal18, §7.2, Proposition 7.2.4, printed pp. 64–65](../audits/literature/Wal18/Yin_U001.md#wal18-u001) for sequential compactness of probabilities on a compact metric space, at the recorded diagonal-subsequence proof scope.

First suppose \(n\to\infty\).
For each fixed \(j\), the coefficients of \(A=B/C\) through degree \(j\) are bounded in terms of \(j,L\).
This follows successively from \(CA=B\), \(|C(0)|\ge1\) and the coefficient bounds on \(B,C\).
The formula for \(F\) gives \(F\equiv A^s\bmod z^n\) since \(N-1\ge n\).
For \(1\le j<n\), the coefficient of degree \(j\) of \(-\partial F/F\) is therefore \(s\) times that of \(-\partial A/A\).
The former is \(\sum_l\beta_l^j\) by expanding the linear factors at zero, and the latter is bounded for fixed \(j\) by division using \(A(0)=1\).
Thus the normalized sums tend to zero since \(s/(2N)=1/(2n)\).
All positive Fourier moments of every limit vanish, and the negative ones vanish by conjugation.
The [qualitative trigonometric approximation in the proof of Tao10, Proposition 9](../audits/literature/Tao10/Yin_U001.md#fejer-rate) identifies the limit as \(\omega\).
Only convergence for each continuous function is needed here, with no error rate.

Now take a subsequence with \(n\) bounded.
We may pass to fixed \(n\) and fixed \(U\), since \(A\) has bounded degree and bounded integer coefficients by the same division and uniquely determines \(U\).
We detail the effect of possible repeated factors.
For an irreducible monic factor of degree \(d'\) of \(F\), a root has [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) at most \(\mu/d'\), by additivity and nonnegativity on the integral factors.
Along any sequence of these factors with degrees tending to infinity, their full root probabilities tend to \(\omega\) by [Bil97, Theorem 1.1, printed pp. 465–467](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures).
The roots are nonzero and the sequence is strict in the one-dimensional torus because every proper algebraic subgroup is finite and the degrees tend to infinity.
We use the theorem at the recorded statement and applicability scope for bounded continuous tests.
Its original proof was outside that inspection.

Among factors of each bounded degree only finitely many occur, by the coefficient bound from the root product.
After passing to a diagonal subsequence the fraction of the full degree accounted for by each fixed irreducible factor, including repetitions, has a limit \(p_j\).
Let \(\gamma_j\) be the uniform probability on its roots.
Every positive \(p_j\) comes from a measure-zero factor, hence a cyclotomic factor by the [measure-one criterion with the multiplicity qualification in Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
The limit of the full root probabilities along this subsequence is
\[
           \Big(1-\sum_j p_j\Big)\omega+\sum_j p_j\gamma_j .
\]
Indeed, for each fixed continuous test the errors from replacing all factors of degree above a cutoff by \(\omega\) tend uniformly to zero as the cutoff grows on the tail.
A failure would select factors of growing degrees contradicting the preceding application of Bil97.
For each fixed cutoff the finitely many other weights converge, and \(\sum_j p_j\le1\) by finite partial sums.

<a id="atoms"></a>
## Why no fixed trace can carry positive limiting mass

Let \(\lambda\) be the limit of the probabilities on the \(N\) roots of \(Q\) along this subsequence.
It is the image of the preceding limit under \(z\mapsto x(z)\), since every trace root gives two lifts with multiplicity even at \(\pm2\).
It is supported on \([-2,2]\).
The image of \(\omega\) has no atoms since each fiber is finite.
Thus an atom of \(\lambda\) must occur as an exact root of \(Q\) with multiplicity at least a positive fraction of \(N\) eventually on this same subsequence.

For any polynomial \(B_0\) set
\[
              M_{B_0}(u)=\frac1n\sum_{U(t)=u}B_0(t)
\]
with multiplicities.
This is a fixed polynomial in \(u\), since the power sums are polynomial in the coefficients of the monic \(U-u\) by formal expansion of its logarithmic derivative at infinity.
Let \(\lambda_N\) denote the empirical probability on the roots of \(Q\) and \(\lambda_N^+\) that on the roots of \(Q+X=S\circ U\).
Their moments agree through degree \(N-2\), because the reversed monic polynomials agree modulo \(z^{N-1}\).
Also
\[
 \int B_0\,d\lambda_N^+=\int M_{B_0}(U(y))\,d\lambda_N^+(y)
\]
by grouping the roots over each root of \(S\) with its multiplicity.
Both test polynomials have fixed degree, so both measures on this last line may be replaced by \(\lambda_N\) for large \(N\).
Passing to the limit gives the identity with \(\lambda\) on both sides.

Put \(\tau=U_*\lambda\).
Expanding \(1/(w-y)\) at infinity and summing the polynomial identities gives
\[
 \int\frac{d\lambda(y)}{w-y}
       =\frac{U'(w)}n\int\frac{d\tau(u)}{U(w)-u}.                     \tag{7}
\]
Indeed the fibers above the compact \(U([-2,2])\) are uniformly bounded for fixed \(U\), so the expansions converge uniformly for sufficiently large \(|w|\).
The sum of \(1/(w-t)\) over each fiber equals \(U'(w)/(U(w)-u)\) by factorization.
Both sides are analytic wherever \(\Im U(w)\ne0\), since \(U\) is real on the real axis.
Every connected component of this open set is unbounded.
On a bounded component the harmonic polynomial \(\Im U\) would have zero boundary values and constant strict sign inside, contradicting the mean value property at an interior extremum.
Analytic continuation therefore gives (7) on every component.

Suppose \(a\) is an atom and \(u_0=U(a)\).
Then \(\tau\{u_0\}>0\).
For any root \(w_0\) of \(U-u_0\) of order \(e\), write \(U(w)-u_0=b(w-w_0)^e+O(|w-w_0|^{e+1})\) with \(b\ne0\).
Approach along \(w=w_0+r e^{i\theta}\) with \(\Im(b e^{ie\theta})\ne0\), also taking \(\sin\theta\ne0\).
The ratio \((U(w)-u_0)/(U(w)-u)\) is uniformly bounded for real \(u\) by \(|U(w)-u_0|/|\Im U(w)|\), and tends to the indicator of \(u=u_0\).
For real \(w_0\) the analogous ratio \((w-w_0)/(w-y)\) is bounded by \(1/|\sin\theta|\) for real \(y\).
For nonreal \(w_0\) it tends uniformly to zero on the support of \(\lambda\).
Multiplying (7) by \(w-w_0\), using \((w-w_0)U'(w)/(U(w)-u_0)\to e\) and [bounded convergence on probabilities](../audits/literature/Tao11/Yin_U001.md#bounded-convergence), we obtain
\[
                      \lambda\{w_0\}=\frac en\tau\{u_0\}>0 .
\]
Thus every point of the fiber is a persistent trace root.
Two distinct points in it cannot both solve \(S(U(y))=y\) for the same \(S\).
If the fiber consists of \(a\) alone, then \(e=n\ge2\) and \(Q'(a)=S'(U(a))U'(a)-1=-1\), contradicting growing multiplicity.
Hence there are no atoms and all \(p_j\) vanish.
This proves the required convergence for bounded \(n\) as well, since every subsequence admits a further subsequence of one of the two kinds just treated.

<a id="uniform"></a>
## Vanishing of the excess multiplicity at every level

Return to the [circle calculation](#circle) for any sequence of real monic \(Q\) with \(N\to\infty\), \(\mu\to0\) and empirical root probabilities of \(F\) converging to \(\omega\).
Then
\[
                        \sup_{c\in\mathbb C} E_c(Q)\to0 .             \tag{8}
\]
Indeed on every closed disk of radius \(r_1<1\),
\[
                H\to1,\qquad \frac{\log|F|}{N}\to0
\]
uniformly.
In the formulas for \(H\) and \(\log|F|\) the kernels \((1+\beta z)/(1-\beta z)\) and \(\log|1-\beta z|\) are continuous on a common compact product on the tail, since \(e^\mu r_1<1\) with a fixed margin.
Uniformity follows by a finite net in \(z\).
The respective means in \(\beta\) against \(\omega\) are one and zero by the power series on that disk.

No repeated root of any \(Y_c\) can then occur at \(0<|z|\le r_1\).
In fact such a root would give \(\partial f=-\partial x\), whereas
\[
 |z\partial f|=N |z|^{1-N}|F||H|
       \ge \tfrac12 N r_1^{1-N}\exp(-o(N))\longrightarrow\infty,
 \qquad |z\partial x|\le2 .
\]
Fix \(0<r_0<r_1<1\).
For each \(c\) choose a radius \(r\in[r_0,r_1]\) at distance at least \((r_1-r_0)/3\) from the modulus of the possible interior root of \(zD_c\).
Any other root has modulus at least one.
Thus \(\partial D_c/D_c\) is uniformly bounded there by a constant depending only on \(r_0,r_1\).
It follows that \(m_r(L_c)=o(1)\) uniformly in \(c\).
All repeated roots contributing to \(E_c(Q)\) now have their interior lifts outside this radius, so the [same annular inequality](#levels) and (1) give
\[
        \limsup\sup_c E_c(Q)\le\log(1/r_0).
\]
Letting \(r_0\uparrow1\) proves (8).
In particular, for the compositions, (3) and (8) imply
\[
                         \max_{S'(t)=0}\Phi(t)\to0 .                  \tag{9}
\]

<a id="limits"></a>
## The image of the circle and the critical points

Use a subscript \(i\) for the varying polynomials and degrees.
Let \(\nu_i\) be the law of \(V_i\) under \(\omega\) and let \(\sigma_i\) put mass \(k_t/(s_i-1)\) at each distinct critical point \(t\) of \(S_i\).
For the nonnegative functions below we use both orders of integration from [Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201](../audits/literature/Tao11/Yin_U001.md#fubini) on products of Borel probabilities or with Lebesgue measure on the positive half-line.
For signed kernels we apply it separately to the two parts after checking finiteness.
The cited source account checks the statement and the order of the integrals without a full proof audit.

By (6) the integral of \(\log^-|v-t|\) against \(\nu_i\) is bounded uniformly in \(i,t\), by integration over \(|v-t|<e^{-u}\), \(u\ge0\).
Choose \(M\ge1\) with \(\nu_i([-M,M])\ge1/2\) by the other bound in (6).
For \(|t|>2M\) this gives
\[
                   \Phi_i(t)\ge\tfrac12\log(|t|/2)-O(1).
\]
Consequently (9) confines all the \(\sigma_i\) to one compact disk on the tail.

Pass to a subsequence on which \(\sigma_i\to\sigma\) and \(\nu_i\to\nu\) weakly.
For the second passage one may first use the [compact probability result](../audits/literature/Wal18/Yin_U001.md#wal18-u001) on the compactification \([-\infty,\infty]\) identified with a closed interval by \(\arctan\).
The tail bound in (6) excludes mass at infinity and permits truncation outside large compact intervals for any bounded continuous test.
Both bounds in (6) hold for \(\nu\) with a possible change in the constants.
Indeed a continuous cutoff equal to one on a closed ball of radius \(u\) and supported in the ball of radius \(2u\) gives the first bound, using the trivial bound for \(u>1/2\).
A cutoff on the tails starting at \(1/(2u)\) gives the second.
In particular \(\nu\) is nonatomic.

It follows that
\[
 \Phi_i(t)\longrightarrow \Phi_\infty(t)=\int\log|v-t|\,d\nu(v)
                     \quad\text{locally uniformly in }t\in\mathbb C .
\]
For the lower truncation at \(-K\), the integrated error is bounded by
\(\int_K^\infty O(e^{-\eta u})\,du\) for every \(t\).
For the upper truncation at \(K\) and \(t\) in a fixed compact set, the same estimate holds for large \(K\), since \(|v-t|>e^u\) forces \(|v|>e^u/2\).
The doubly truncated kernel is bounded and continuous, with its value at coincidence given by the lower truncation.
Its dependence on \(t\) is uniformly Lipschitz for fixed \(K\), so a finite net gives uniform convergence on compact sets.
This also proves continuity of the limit.
We will need convergence of the logarithmic energies
\[
 \mathcal E(\nu_i)=\iint\log|v-w|\,d\nu_i(v)d\nu_i(w)
                   \longrightarrow\mathcal E(\nu).                  \tag{10}
\]
The lower truncation error is uniform in \(w\).
For the upper one, \(|v-w|>e^u\) requires at least one of \(|v|,|w|\) to exceed \(e^u/2\).
Thus the two parts are integrable and the truncation errors tend uniformly to zero.
For fixed truncations, integrate first in \(v\), use the preceding compact uniform convergence in \(w\), and control the remaining tails by boundedness and (6).
Weak convergence in \(w\) gives (10).

Since each \(\Phi_i\ge0\), we have \(\Phi_\infty\ge0\) everywhere.
By (9) and the uniform convergence on the disk containing the critical points, \(\int\Phi_\infty\,d\sigma=0\).
Continuity then gives \(\Phi_\infty=0\) throughout \(\operatorname{supp}\sigma\).
For a nonreal \(t\), \(\log|v-t|>\log|v-\Re t|\) for real \(v\) apart from the null exceptional point, so \(\Phi_\infty(t)>\Phi_\infty(\Re t)\ge0\).
Hence \(\sigma\) is supported on the real line.

<a id="support"></a>
## Where the limiting potential can vanish

For real \(v\) set \(p(v)=\int\log|v-t|\,d\sigma(t)\), allowing the value \(-\infty\).
Suppose \(v_0\in\operatorname{supp}\nu\) satisfies \(p(v_0)<0\).
Truncate the kernel from below at \(-K\) with \(K\) large enough for its integral there to be less than \(-3\epsilon\) for some \(\epsilon>0\).
Such \(K\) exists by monotone convergence of the negative parts and compact support of \(\sigma\).
Continuity gives a bounded closed interval \(I\) about \(v_0\), with \(v_0\) in its interior, on which that truncated potential is less than \(-2\epsilon\).
The corresponding integrals against \(\sigma_i\) converge uniformly on \(I\) by compactness, continuity and a finite net, with the critical points before passage to the limit allowed to be complex.
Since \(R_i=S_i'/s_i\) is monic, we get for all large \(i\)
\[
 \frac{\log|R_i(v)|}{s_i-1}
       =\int\log|v-t|\,d\sigma_i(t)\le-\epsilon
                                   \qquad(v\in I).
\]
Thus
\[
 \sup_{v\in I}|S_i(v)-S_i(v_0)|
        \le |I|s_i\exp(-\epsilon(s_i-1)).
\]
By weak convergence, \(\nu_i(I)\) stays bounded below by a positive constant, as seen by a nonnegative continuous test supported inside \(I\) and positive at \(v_0\).
With \(c=S_i(v_0)\), the negative logarithmic integral in (2) is at least
\[
           \nu_i(I)\big(\epsilon(s_i-1)-\log(|I|s_i)\big)
\]
for large \(i\).
This tends to infinity since \(s_i\to\infty\), contradicting uniformity in \(c\).

We have proved \(p\ge0\) on \(\operatorname{supp}\nu\).
The uniform small-ball bound for \(\nu\) controls the integral of the negative part of the mixed kernel.
For the positive part use \(\log^+|v-t|\le\log2+\log^+|v|+\log^+|t|\), the tail bound for \(\nu\) and compact support of \(\sigma\).
Consequently
\[
                    \int p\,d\nu=\int\Phi_\infty\,d\sigma=0.
\]
On each complementary real interval of \(\operatorname{supp}\sigma\), differentiation on compact subintervals gives \(p''(v)=-\int(v-t)^{-2}d\sigma(t)<0\).
Each interval therefore contains at most two zeros of \(p\).
There are at most countably many intervals and \(\nu\) is nonatomic.
Since \(p=0\) almost everywhere for \(\nu\), the measure \(\nu\) is concentrated on \(\operatorname{supp}\sigma\).
There \(\Phi_\infty\) vanishes, whence \(\mathcal E(\nu)=\int\Phi_\infty\,d\nu=0\).
By (10), \(\mathcal E(\nu_i)\to0\) along the chosen subsequence.

<a id="interval"></a>
## The integral difference and the image interval

We now apply the [difference argument of C345 v952](Yin_C_G0345_v952.md#difference) with (5) and (10).
For each fixed \(i\), the Laurent polynomial \(V_i(w)-V_i(z)\) is nonzero and has two-variable logarithmic measure \(\mathcal E(\nu_i)\) by the integrability just proved.
For \(l\ge2\) put
\[
             D_{i,l}(z)=z^{n_i l}\big(V_i(z^l)-V_i(z)\big).
\]
This is an integer polynomial with constant and leading coefficients one by the two extreme Laurent terms of \(V_i\).
Invariance of \(\omega\) under powering gives \(J(D_{i,l})\le\log2+2J(V_i)\).
The [bounded positive logarithm consequence](#tails) places all \(m(D_{i,l})\) in a single closed set \(\{0\}\cup[\delta_*,\infty)\) with \(\delta_*>0\).

For this fixed \(i\), [Lawton's specialization theorem as stated in Den09 v1, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) gives \(m(D_{i,l})\to\mathcal E(\nu_i)\) as \(l\to\infty\).
The vector \((1,l)\) has shortest nonzero integral relation of sup norm \(l\), the monomial has modulus one, and the multiplicative measures have a positive limit so we can take logarithms.
We use the recorded statement including zeros, without an audit of Lawton's original proof.
Thus \(\mathcal E(\nu_i)\) belongs to that same closed set for every \(i\).
Only now let \(i\) grow to conclude \(\mathcal E(\nu_i)=0\) eventually on the subsequence.

For such an \(i\) use the [interval argument of C345 v952](Yin_C_G0345_v952.md#interval), suppressing \(i\).
The support of the image measure is the full interval \(U([-2,2])\), since \(x(\mathbb T)=[-2,2]\) and arclength has full support.
The continuous nonnegative potential \(\Phi\) vanishes there by the zero energy.
Its continuity for each input follows from (6) by the same lower truncation as in [the convergence of potentials](#limits).
If the interval has midpoint \(b\) and length \(l_0>0\), average \(\Phi\) against the law of \(b+(l_0/4)x\).
For each \(v\) in the interval the inner mean of \(\log|v-b-(l_0/4)x|\) is \(\log(l_0/4)\), since \(4(v-b)/l_0\in[-2,2]\) and its reciprocal quadratic contributes zero.
The positive part is bounded on this compact product and the inner mean is finite and constant, justifying the interchange.
Hence \(l_0=4\).

Write \(C_0=2,\ C_1=X,\ C_{j+1}=XC_j-C_{j-1}\), so \(C_j(x)=z^j+z^{-j}\) and \(C_j\) is monic integral for \(j\ge1\).
At the decreasing nodes \(x_j=2\cos(j\pi/n)\), \(0\le j\le n\), we have \((-1)^j(U-b-C_n)(x_j)\le0\).
The coefficient of degree \(n\) in the interpolation formula for \(U-b-C_n\) is zero by monicity.
It is the sum of \((U-b-C_n)(x_j)/\prod_{k\ne j}(x_j-x_k)\), all nonpositive since the denominator has sign \((-1)^j\).
Every summand vanishes and \(U=C_n+b\).
The constant is integral by comparing coefficients, and reversing the earlier integer translation preserves this form.

<a id="rotation"></a>
## Three polynomials over a cyclotomic field

Take a primitive \(n\)-th root of unity \(\zeta\ne1\).
Since \(n\mid N\) and \(V(\zeta z)=V(z)\), the identity \(F=z^N(S(V)-x)\) gives
\[
        F(z)-F(\zeta z)=(\zeta^{-1}-1)D(z),\qquad
                   D(z)=z^{N-1}(1-\zeta z^2).
\]
The first two polynomials have constant coefficient one and their difference is nonzero, so they are nonproportional.
The third vanishes at zero and is nonzero, which gives both remaining nonproportionalities.

Every common zero is a root of \(1-\zeta z^2\), since \(F(0)=1\).
These two possible zeros are distinct roots of unity and simple in \(D\).
Let \(J_0\) be the product of \(1-z/\xi\) over the common zeros \(\xi\), with the empty product allowed.
The relation shows that dividing the three entries by \(J_0\) removes exactly the common divisor, including the correct minimum orders.
All factors \(1-z/\xi\) have algebraic integer coefficients and unit leading coefficient in \(\mathbb Q(\mu_{2n})\), since \(\xi^{2n}=1\).
Polynomial division therefore gives algebraic integer coefficients for all three quotients in this field.
The remainders vanish by divisibility over \(\mathbb C\).
As \(J_0(0)=1\), the first nonzero coefficient in increasing degree is one in each quotient.
They retain the same relation and all three nonproportionalities.

At every embedding of the field the divisor has measure zero and the third quotient has measure zero.
The first two quotients each have measure \(\mu\) at every embedding, since the embeddings fix \(F\) and replace \(\zeta\) by another unit-circle rotation.
The maximum over embeddings of the sum is exactly \(2\mu\).
Adjoining all coefficients gives relative degree one over \(\mathbb Q(\mu_\infty)\), uniformly in \(n\).
Thus [C978 v8, (1)](Yin_C_G0978_v8.md#statement) with relative degree bound one gives \(2\mu\ge\epsilon_1>0\), since \(\mu>0\).
This contradiction proves the asserted gap.

<a id="records"></a>
## The trace of a strict record with an arbitrary zero-measure factor

By [C933 v35, (9) and the record reduction](Yin_C_G0933_v35.md#records), along the stated sequence \(d\to\infty\) and eventually \(P\) is monic irreducible reciprocal of even degree \(2N\) with constant term one.
The reciprocity step uses [Smy71, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) below the strict bound \(m(P)<\log\theta_0\) for the real root \(\theta_0>1\) of \(X^3-X-1\).
Every root of \(P\) is an algebraic integer different from zero and one, and [the recorded inspection](../audits/literature/Smy71/Yin_U001.md#smy71-u001) covers the published proof.
In the basis \(1,C_1,\ldots,C_N\), symmetry expresses \(z^{-N}P(z)\) uniquely as \(Q(x)\) for a monic integral \(Q\) of degree \(N\).
Irreducibility, growing degree and absolute height \(m(P)/(2N)\to0\) give convergence of the full root probabilities to \(\omega\) by [Bil97, Theorem 1.1](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) with the same strictness check as [above](#moments).
Thus [the uniform estimate (8)](#uniform) applies directly to \(Q\).

For every monic integral \(T\) with \(m(T^\sharp)=0\), \((QT)^\sharp=P T^\sharp\) has measure \(m(P)\).
Suppose \(W=QT+X\) decomposes over \(\mathbb C\) as \(R_0\circ A_0\) with both degrees at least two.
We use just the [descent calculation of C345 v952](Yin_C_G0345_v952.md#records), which requires monicity and integrality of \(W\).
For \(a=\operatorname{lc}A_0\) and \(b=A_0(0)\), set \(U=(A_0-b)/a\) and \(S(Y)=R_0(aY+b)\).
Both are monic, \(U(0)=0\), and \(S\circ U=W\).
Write \(s=\deg S,\ n=\deg U\).
For \(1\le j<n\) the coefficient at degree \(sn-j\) in \(W\) comes only from \(U^s\).
It equals \(s\) times the coefficient of degree \(n-j\) in \(U\) plus an integer polynomial in the previously determined higher coefficients.
Induction gives rational coefficients of \(U\).
For any root \(y\) of \(S\), the monic polynomial \(U-y\) divides \(W\) over \(\mathbb C\), so its coefficients are algebraic integers by the root product, including multiplicities.
Hence the nonconstant coefficients of \(U\) are rational algebraic integers and \(U\in\mathbb Z[X]\).
Successively subtracting the leading multiple of each monic \(U^j\) in descending order recovers every coefficient of \(S\) in \(\mathbb Z\).
We may therefore apply the gap to \(S\circ U-X=QT\).
It gives \(m(P)=m((S\circ U-X)^\sharp)\ge\delta\), impossible on the tail independently of \(T\).

<a id="examples"></a>
## Zero measure and an exterior root approaching one

For \(U=C_n,\ S=C_s\), one has \(S(U(x))=z^{sn}+z^{-sn}\), so
\[
             F=(z^{sn-1}-1)(z^{sn+1}-1).
\]
This gives zero measure with all multiplicities retained.

For \(U=C_n,\ S(X)=X^2-3\) the lift is
\[
              F=z^{4n}-z^{2n+1}-z^{2n}-z^{2n-1}+1 .
\]
This is the five-term polynomial used in [C1005 v2](Yin_C_G1005_v2.md#statement) on its specified multiples of six.
Here for every \(n\ge2\) it has a root \(e^{v_n}\) with \(0<v_n<1/n\).
Indeed \(2\cosh(2nv)-2\cosh v-1\) is negative at zero and positive at \(1/n\).
Thus \(m(F)>0\) and the selected exterior root tends to one.
The gap concerns the sum over all exterior roots.

<a id="scope"></a>
## The remaining cofactor

The gap excludes this family of complete fixed point equations as a source of shrinking positive measures.
For a record trace \(Q\), a congruence \(S(U(X))\equiv X\bmod Q(X)\) would only give divisibility.
For monic integral maps of the stated degrees its monic integral cofactor \(T=(S\circ U-X)/Q\) would satisfy \(m(P)+m(T^\sharp)\ge\delta\).
The argument supplies no construction of such maps with \(m(T^\sharp)\to0\) on a subsequence of every shrinking sequence of records.
The unrestricted alternatives in the [common contract](../tasks/Yin_T_G0002_v1.md#contract) remain open.

## Assessment history

### Decision fixed-point-gap

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:46 |
| status | proved |
| reason | I adopt the two stated results and both examples after R3113 and R3114. I checked the order inequality even at simultaneous zeros, uniform choice of the annuli, the negative logarithmic bound for the derivative at a real argument, and the atom argument for bounded inner degree. I checked the order of the two limits for the integral difference and the three normalized quotients after common roots are discarded. Both reviews checked the required current estimate in C147 v199 directly despite the historical R1473 digest discrepancy. They confirmed the particular C978 v7 extraction needed by C978 v8. The conclusion covers arbitrary zero-measure padding of the stated kind. An inverse congruence with an uncontrolled cofactor is still insufficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v1](#statement) | There is an absolute positive gap for the complete reciprocal lifts of fixed point equations for compositions of two monic integer polynomials of degrees at least two. On shrinking records the excess multiplicity weighted by the trace height vanishes uniformly at all levels of the trace plus the variable. Even after multiplying the trace by any monic integral polynomial of zero lifted measure, adding the variable eventually gives an indecomposable polynomial. |
| argument | [Logarithmic derivative](#circle) | Reflection and a bound uniform in the complex level. |
| argument | [Repeated roots](#levels) | Annular comparison at simultaneous zeros and a uniform singular integral. |
| argument | [Inner map](#inner) | Using critical points to control the positive logarithm after translation. |
| argument | [Concentration](#tails) | Uniform control of the image probabilities near small and large values. |
| argument | [Distribution](#moments) | Growing degree and the possible bounded degree atoms. |
| argument | [Full fibers](#atoms) | Propagation of a limiting atom and the fixed point obstruction. |
| argument | [All levels](#uniform) | Improving the excess estimate using equidistribution. |
| argument | [Critical values](#limits) | Compactness and convergence of logarithmic potentials. |
| argument | [Vanishing energy](#support) | The support constraint from the derivative of the outer map. |
| argument | [Chebyshev map](#interval) | Integral difference and specialization before passage to large degree. |
| argument | [Three polynomials](#rotation) | Common roots and uniformity in the conductor. |
| argument | [Consequences](#records) | Complex decomposition descends to monic integral maps. |
| argument | [Boundary cases](#examples) | Zero measure and one exterior root approaching one. |
| argument | [Cofactor](#scope) | Cost of a general inverse congruence. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | Trace lift. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#difference) | Difference in two variables. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#interval) | Interval and alternation. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#records) | Descent to integral maps. |
| dependency | [C345 v902](Yin_C_G0345_v902.md#derivatives) | Half moment of a logarithmic derivative. |
| dependency | [C147 v199](Yin_C_G0147_v199.md#height) | Short integral presentation. |
| dependency | [C147 v198](Yin_C_G0147_v198.md#gap) | Bounded positive logarithm gap. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | Three directions over the field of roots of unity. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalized integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Treatment of the leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#bounded-convergence) | Convergence under the integral. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product averages. |
| dependency | [BS13](../audits/literature/BS13/Yin_U001.md#bs13-u001) | Measurable-set estimate. |
| dependency | [Wal18](../audits/literature/Wal18/Yin_U001.md#wal18-u001) | Sequential compactness of probability measures on a compact metric space. |
| dependency | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Approximation on the circle. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Orbit height normalization. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Small height and distinct Galois orbits. |
| dependency | [Den09 U002](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Lawton specialization at a fixed input. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the plastic number. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the retained source check. |
| support | [C1005 v2](Yin_C_G1005_v2.md#statement) | The five-term comparison. |
| review | [R3113](../audits/reviews/Yin_R_G3113_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3114](../audits/reviews/Yin_R_G3114_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-fixed-point-gap)
