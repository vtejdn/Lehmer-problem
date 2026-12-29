---
author: Yin
---

# The common sum forces two independent logarithms at the last rank increase

On 29 December 2026 UTC I investigated [the two cancelling pairs in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) in draft D185 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I ask whether the [growth bound (13)](Yin_C_G0974_v2.md#bounded) can hold without separate restrictions on the deep zeros and poles of the two quotients.
One real linear combination suffices, and if the height diverges then [the deep points must also have close neighbors with different signed phases](#neighbors).

<a id="statement"></a>
## One linear combination suffices

Take four nonzero integer polynomials \(f_1,f_2,f_3,f_4\) of sum zero, any three linearly independent over \(\mathbb Q\).
Assume the [two-pair hypotheses](Yin_C_G0974_v2.md#pairs) with \(0\le a\le q/2\).
Write
\[
 A=f_1,\qquad B=-f_2,\qquad C=-f_3,\qquad D=f_4,\qquad
 S=A-B=C-D,\quad \operatorname{ord}_0 S=q .
\]
Here \(A,B\) have order zero and \(C,D\) have order \(a\).
The initial coefficients are signs, equal within each pair.
We assume the coefficient rows increase in rank at \(0,p,q\) with \(0<p<q\), as in the [four-term estimate](Yin_C_G0974_v1.md#test).
Let \(\mu=\sum_i m(f_i)\le M_0\) for [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Throughout, use natural logarithms, probability arclength \(\nu\), and
\[
 r_N=e^{-1/N},\quad m_r(F)=\int\log|F(r\zeta)|\,d\nu(\zeta),\quad
 H_N=\int\log\max_i |f_i(r_N\zeta)|\,d\nu(\zeta).
\]
Let \(K_N\) be the same height after removing each initial monomial.
Write \(U=A/B,\ V=C/D\), and for each distinct zero or pole \(\alpha\) of either quotient in the open unit disk put
\[
 t_\alpha=\log(1/|\alpha|),\qquad
 v_\alpha=(\operatorname{ord}_\alpha U,\operatorname{ord}_\alpha V).
\]
The origin never occurs since \(U(0)=V(0)=1\).

Fix \(\beta>0\), \(C_1<\infty\) and a nonnegative integer \(k\).
Suppose there is a real vector \(\lambda=(\lambda_1,\lambda_2)\) with \(\|\lambda\|_\infty=1\) and a set \(E\) of at most \(k\) distinct points such that
\[
             \sum_{\alpha\notin E} |\lambda\cdot v_\alpha|\,
                   t_\alpha e^{\beta q t_\alpha}\le C_1 .             \tag{1}
\]
Both choices may depend on the input.
Then for every \(\eta>0\),
\[
            \boxed{\quad K_N\ll_{\eta,\beta,C_1,k,M_0}
                                    1+(N/q)^\eta\qquad(N\ge1).\quad} \tag{2}
\]
This replaces the [two bounds (14)](Yin_C_G0974_v2.md#exterior) by a single bound after cancellation of signed orders.
For example (2) follows if outside \(E\) all vectors with \(q t_\alpha>L\) lie on a single line through zero, for fixed \(L\).
Take a perpendicular vector and use \(\sum_\alpha\|v_\alpha\|_1 t_\alpha\le\mu\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), giving \(C_1=M_0 e^{\beta L}\).
In particular (2) applies with no depth restriction if the four entries together have only one distinct noncyclotomic irreducible factor other than \(z\).
Indeed every root of this factor gives the same order vector before discarding zero vectors.

<a id="difference"></a>
## The height of the sum on a smaller circle

Fix \(b\ge1\) with \(b\le q\), put \(N=q/b,\ r=r_N\), and write \(J=2+H_{2q}\).
With constants depending at most on \(M_0\) we claim
\[
                 H_N-m_r(S)=O(b+\log J).                            \tag{3}
\]
We first control the logarithmic derivative of a quotient even when \(S\) has large measure.
Write \(\partial=z\,d/dz\) and put \(R=r_{2q}\).
On \(|z|=r\), for each \(P\in\{A,B,C,D\}\),
\[
              \int\log^+\left|\frac{\partial\log(S/P)}q\right|d\nu
                             \ll 1+\log J .                          \tag{4}
\]
Here and below the numerator \(\partial\log F\) means \(zF'/F\).
Indeed on radius \(R\) the means of \(\log|S|\) and \(\log|P|\) are at least \(-1/2\) by their nonzero integral initial coefficients.
The mean log maximum of \(S,P\) there is at most \(H_{2q}+\log2\), so the mean absolute value of \(\log|S/P|\) is \(O(J)\).
Rescale to this disk and use [reflection](Yin_C_G0917_v86.md#reflection) on the polynomial parts after removing powers of the rescaled variable and retaining all scalar factors.
The resulting zero-free quotient has the same boundary log modulus.
By the [Poisson derivative estimate](Yin_C_G0917_v100.md#dilation), its Euler logarithmic derivative on modulus \(r/R\), divided by \(q\), has first absolute moment \(O(J)\) since \(r/R\le e^{-1/(2q)}\).

There are \(O(qJ)\) nonzero zeros of \(SP\) in \(|z|<R\) counting multiplicities.
Indeed each costs at least \(1/(4q)\) in Jensen's formula on \(r_{4q}\), after monomial removal, giving the count with \(2+H_{4q}\) in place of \(J\).
The [growth estimate following (13)](Yin_C_G0974_v2.md#bounded) with exponent one gives \(2+H_{4q}\ll J\) by monotonicity of the radial height.
The Blaschke corrections therefore give \(O(qJ)\) numerator and denominator linear factors in total.
For their logarithmic derivatives on \(|z|=r\), apply the [five-group estimate (7)](Yin_C_G0917_v94.md#green) after this dilation, with normalizing divisor \(q\) and exponents \(1,-1\).
It gives an integrated positive logarithm \(O(1+\log J)\).
The monomial contribution after division by \(q\) has modulus at most one.
Combining the three bounds by the triangle inequality and concavity of \(\log(1+x)\) proves (4).

Now let \((P,Q)=(A,B)\) or \((C,D)\), with common initial order \(d\), and put \(F=P/Q\).
Then \(F-1=S/Q\) has order \(h=q-d\ge q/2\).
The function \(X=\partial\log F/q\) has the same order with initial coefficient of modulus \((h/q)|[z^q]S|\ge 1/2\).
Its nonzero poles are simple and their summed depths are at most \(\mu\), since they are roots of \(PQ\).
Consequently
\[
      m_r(X)\ge\log\big((h/q)|[z^q]S|\big)-hb/q-\mu .              \tag{5}
\]
The [omitted-column determinant](../audits/literature/BM86/Yin_U001.md#minimal-relation) on \(P,Q,S=P-Q\) here reduces to the two identities
\[
              QX=S\,\partial\log(S/P)/q,\qquad
              PX=S\,\partial\log(S/Q)/q .
\]
Use (4) and (5) after taking the larger modulus of the two left sides.
As \(|S|\le2\max(|P|,|Q|)\), we obtain
\[
  \int\left|\log\max(|P|,|Q|)-\log|S|\right|d\nu
                        \ll b+\log J .                              \tag{6}
\]
Taking the maximum over the two pairs proves (3).

<a id="directions"></a>
## Two logarithms with a lower bound in every real direction

On the same circle put \(x=\log|U|\), \(y=\log|V|\).
The logarithms of the two pair maxima have means \(H_N+O(b+\log J)\) by (3) and (6).
For each entry the mean log modulus lies between \(-b\) and \(\mu\), by Jensen.
Using \(2\log\max(|P|,|Q|)=\log|PQ|+|\log|P/Q||\) gives
\[
              \|x\|_1=2H_N+O(b+\log J),\qquad
              \|y\|_1=2H_N+O(b+\log J)                            \tag{7}
\]
for the two norms separately.
Two further comparisons use the same sum,
\[
                 AD-BC=S(D-B),\qquad AC-BD=S(A+D).
\]
The two remaining factors on the right are sums of pairs of the original entries.
They are nonzero and of order at most \(q\), since a relation on the rows at \(0,p,q\) is a multiple of the four-term relation.
Thus each has mean log modulus at least \(-b\), using its nonzero integral initial coefficient.
For each product difference \(L-M\) on the left,
\[
              \|\log|L/M|\|_1
                 \ge 2m_r(L-M)-2\log2-m_r(LM).
\]
As \(LM=ABCD\) in both cases, (3) gives
\[
                     \|x\pm y\|_1\ge 2H_N-O(b+\log J).             \tag{8}
\]

In particular, for every real \(\lambda\) of maximum norm one,
\[
      \boxed{\quad\|\lambda_1 x+\lambda_2 y\|_1
                \ge H_N-O(b+\log J).\quad}                        \tag{9}
\]
After changing overall sign and interchanging \(x,y\), write the combination as \(x\pm t y\) with \(0\le t\le1\).
Subtract \(t\|y\|_1\) from \(\|x\|_1\), or \((1-t)\|y\|_1\) from \(\|x\pm y\|_1\).
By (7) and (8) the larger lower bound is \(2\max(t,1-t) H_N-O(b+\log J)\), proving (9).

<a id="proof"></a>
## Proof of the growth bound

Suppose (1) holds but \(H_q\to\infty\) along a sequence.
Then \(q\to\infty\) by [the four-term estimate](Yin_C_G0974_v1.md#test), and \(J\ll H_q\) by the [growth estimate before imposing a depth condition](Yin_C_G0974_v2.md#bounded).
Thus the [propagation bound (6)](Yin_C_G0974_v2.md#propagation) applies at \(q\).
For every fixed \(b\ge4\), (9) yields
\[
      \liminf\frac{\|(\lambda_1\log|U|+\lambda_2\log|V|)(r_{q/b}\,\cdot)\|_1}
                       {H_q}\ \ge c>0                              \tag{10}
\]
with the same \(c\) for all these \(b\).

We apply the [Fourier argument for (15)](Yin_C_G0974_v2.md#frequencies) directly to the real combination, without taking any powers of rational functions.
Here are the changes needed for varying real coefficients.
Put \(g=(\lambda_1\log|U|+\lambda_2\log|V|)(R\,\cdot)\), so \(\|g\|_1=O(J)\) by the mean bound used for (4).
For every \(|\alpha|<R\) on the list set
\[
          w_\alpha=\lambda\cdot v_\alpha,\qquad
          \gamma_\alpha=R/\alpha,\qquad u_\alpha=\log|\gamma_\alpha|.
\]
Linearity of the [reflected formula (16)](Yin_C_G0974_v2.md#frequencies) gives
\[
           2\widehat g(n)=\sum_{|\alpha|<R} w_\alpha
                     \frac{\gamma_\alpha^n-\bar\gamma_\alpha^{-n}}n
                            \qquad(1\le n<q/2).
\]
Both formal logarithms vanish in this range.
Real coefficients ensure conjugate symmetry at negative frequencies.
The constant term has modulus at most \(\mu\).
The error in continuing \(g\) by Poisson averaging to the smaller circle has \(L^1\) norm at most \(\sum |w_\alpha|u_\alpha\le\mu\) by reflection after combining orders.

The [shallow interpolation](Yin_C_G0917_v95.md#cutoff) multiplies the cost of each distinct point by \(|w_\alpha|\).
Through any integer \(D\le\beta q\) the total cost off \(E\) is at most \(2C_1\) by (1).
In the [recurrence (18)](Yin_C_G0974_v2.md#recurrence) only the distinct active points of \(E\) occur in the annihilating polynomial.
The formula for the sum \(a(n)\) therefore persists for all real weights.
On the dyadic band of size \(m\), replace the multiplicity sum \(D_m\) there by \(\sum_{m u_\alpha\ge1,\,\alpha\in E}|w_\alpha|\).
The negative powers cost \(O(D_m/m)\) and \(\sum_m D_m/m\le2\mu\) by summing a geometric series for each point.
All inactive terms still have the same shallow interpolation with these absolute weights.
Thus [estimate (17)](Yin_C_G0974_v2.md#frequencies) holds for \(g\) with the same constants and the same cutoff.
Applying the [tail estimate and order of limits](Yin_C_G0974_v2.md#tail) gives
\[
 \lim_{b\to\infty}\limsup
   \frac{\|(\lambda_1\log|U|+\lambda_2\log|V|)(r_{q/b}\,\cdot)\|_1}{H_q}=0 .
\]
This contradicts (10), proving a uniform bound for \(H_q\).
Now the [unconditional growth estimate](Yin_C_G0974_v2.md#bounded) gives (2) for \(N\ge q\), since \(K_N\le H_N+a/N\).
For \(N\le q\) use \(K_N\le K_q\).

<a id="consequences"></a>
## What divergence requires of the roots

Suppose \(H_q\to\infty\), without imposing (1).
For each fixed \(c>0\), after deleting any fixed number of points, the vectors with
\[
                           q t_\alpha>c\log(H_q/\mu)               \tag{11}
\]
still span \(\mathbb R^2\) eventually.
The case \(\mu=0\) is excluded eventually by (2) with an empty list.
If the spanning assertion fails, on a subsequence choose \(\lambda\) perpendicular to the surviving vectors in (11).
For \(\beta=1/(2c)\) the left side of (1) is at most \((\mu H_q)^{1/2}=o(H_q)\).
The proof above still gives a contradiction since \(C_1\) enters additively in [C974 v2, (17)](Yin_C_G0974_v2.md#frequencies) before division by \(H_q\).
In particular arbitrarily many disjoint pairs of nonparallel vectors are necessary, by selecting and deleting two points at a time.

The sum \(S\) has a separate constraint.
For every \(1\le b\le q\),
\[
     \sum_{\substack{0<|\alpha|<1\\ \operatorname{ord}_\alpha S=1}}
              \left(\log(1/|\alpha|)-b/q\right)_+
                           =H_{q/b}+O(b+\log J).                   \tag{12}
\]
Indeed for \(X=\partial\log U/q\), (4) applied with \(P=A,B\) gives \(\int\log^+|X(r_q\zeta)|\,d\nu\ll1+\log J\) by subtraction.
In (5) at \(b=1\), Jensen also retains the contributions of all nonzero zeros of \(X\).
Since \(|[z^q]S|\ge1\), it follows that
\[
   \log|[z^q]S|+
   \sum_{\substack{\alpha\ne0\\ \operatorname{ord}_\alpha X>0}}
       (\operatorname{ord}_\alpha X)\left(\log(1/|\alpha|)-1/q\right)_+
                 \ll 1+\log J .
\]
At each nonzero root \(\alpha\) of \(S\) of multiplicity \(j\), let \(d=\min(\operatorname{ord}_\alpha A,\operatorname{ord}_\alpha B)\).
If \(j>d\), the two orders equal \(d\) and \(U-1=S/B\) has order \(j-d\), so \(X\) has order \(j-d-1\).
In either case \(j-1\le d+(\operatorname{ord}_\alpha X)_+\).
The sum of \(d\log(1/|\alpha|)\) in the disk is at most \(\mu\).
Since \(j\le2(j-1)\) for \(j\ge2\), the total contribution of multiple roots on the left of Jensen's formula for \(S\) at radius \(r_{q/b}\) is \(O(1+\log J)\).
Use (3) and restore the initial monomial to obtain (12).
By propagation, for every fixed \(b\ge4\) the simple roots in (12) therefore contribute at least a fixed positive fraction of \(H_q\) eventually.

<a id="neighbors"></a>
## Close points with different signed phases

Continue to assume \(H_q\to\infty\), put \(H=H_q\) and \(\Lambda=\log(H/\mu)\), and fix \(c>0\).
Take any \(\|\lambda\|_\infty=1\) and keep just the points of (11) with \(w_\alpha=\lambda\cdot v_\alpha\ne0\).
Call this list \(I\) and write \(\alpha=e^{-t_\alpha+i\theta_\alpha}\).
Use radians and let \(|\cdot|_{2\pi}\) denote distance to \(2\pi\mathbb Z\).
For \(x\in\mathbb R\) set
\[
          Z(x)=\sum_I |w_\alpha|e^{x t_\alpha},\qquad
          p_\alpha(x)=|w_\alpha|e^{x t_\alpha}/Z(x),\qquad
          \xi_\alpha(n)=\operatorname{sgn}(w_\alpha)e^{-in\theta_\alpha}.
\]
The list is nonempty eventually by (11).

Fix \(0<\delta<1/4\) and \(0<\varepsilon<1\).
Eventually for all but at most \(\varepsilon q\) integers \(n\) in \([\delta q,(1/2-\delta)q]\), a set of points of \(p(n)\)-mass at least \(1-\varepsilon\) has the following property.
Each \(\alpha\) in this set has a distinct \(\gamma\in I\) satisfying
\[
 \begin{split}
   |t_\alpha-t_\gamma|+|\theta_\alpha-\theta_\gamma|_{2\pi}
      &\le C\,\frac{\min(t_\alpha,t_\gamma)}{\sqrt{\Lambda}},\\
      \Re(\bar\xi_\alpha(n)\xi_\gamma(n))&\le 1/2 .                  \tag{13}
 \end{split}
\]
Here \(C\) depends only on \(c,\delta,\varepsilon,M_0\).
The exceptional frequencies and the choice of neighbors may depend on \(\lambda\).
No assumption on the number of points, their multiplicities or their angles enters (13).
This tests signed phases on the two quotients and allows neighbors to be reused.
The [matching in C917 v75](Yin_C_G0917_v75.md#statement) concerns disjoint pairs when an integral root of large order is available.

<a id="large"></a>
### A small interpolating measure compared with the total mass

For each fixed \(\beta>0\), uniformly over all choices of direction,
\[
                    \sum_\alpha |w_\alpha|t_\alpha e^{\beta q t_\alpha}
                           \gg_\beta H .
\]
Otherwise the sum is \(o(H)\) on a subsequence and the argument following (11) gives a contradiction.
Using the probability weights proportional to \(|w_\alpha|t_\alpha\) and their total at most \(\mu\), the power mean inequality gives, for every fixed positive integer \(l\),
\[
       \sum_\alpha |w_\alpha|t_\alpha e^{l\beta q t_\alpha}
                      \gg_{\beta,l} H (H/\mu)^{l-1}.
\]
Take \(\beta=\delta/(2l)\).
The terms outside \(I\) cost at most \(\mu e^{c\delta\Lambda/2}\) in this last sum.
Since \(e^{nt}\gg_\delta q t e^{\delta q t/2}\) for \(n\ge\delta q,\ t>0\), choosing \(l\) sufficiently large gives
\[
            Z(n)\gg_{\delta,c,L} qH e^{L\Lambda}
                   \quad\text{for every fixed }L>0 .               \tag{14}
\]
As elsewhere constants may also depend on \(M_0\).

There is a complex measure \(\sigma\) on the circle with
\[
 \widehat\sigma(k)=\sum_I w_\alpha e^{k t_\alpha}e^{-ik\theta_\alpha}
        \quad(1\le k<q/2),\qquad
 \|\sigma\|_{\rm TV}\ll q H e^{c\Lambda}.                           \tag{15}
\]
Use \(\widehat\sigma(k)=\int e^{-ik\varphi}\,d\sigma(\varphi)\).
In the [reflected formula above](#proof) all points of \(I\) have \(|\alpha|<R\) eventually.
The remaining points of that formula admit interpolation through \(\lfloor q/2\rfloor\) of total variation at most \(2\mu e^{c\Lambda}\) by [shallow interpolation](Yin_C_G0917_v95.md#cutoff).
Subtract this interpolant from \(2g\,d\nu\) and multiply the indicated coefficients by \(k e^{k/(2q)}\).
This costs a factor \(O(q)\) by the [smooth multiplier estimate](Yin_C_G0917_v25.md#interpolation), using a compactly supported smooth extension of \(x e^{x/2}\) from \([0,1/2]\) at \(x=k/q\).
The missing terms are \(w_\alpha e^{-k(t_\alpha-1/q)}e^{-ik\theta_\alpha}\) for \(\alpha\in I\).
Add them using translated Poisson probabilities since \(t_\alpha>1/q\) eventually.
Their total cost is at most \(\sum_I |w_\alpha|\le\mu q/(c\Lambda)\), proving (15).

<a id="variation"></a>
### Variation near most frequencies

Let \(d(x)=(\log Z)'(x)\).
As in the [variation calculation of C917 v124](Yin_C_G0917_v124.md#variation), \(d\) is the mean depth under \(p(x)\), and \(d'\) is its variance.
In particular \(s=1/d\) is nonincreasing with \(0<s\le q/(c\Lambda)\).
Except for at most \(\varepsilon q\) integers \(n\) in the stated interval,
\[
       |s(n+j)-s(n)|\le K|j|/\Lambda
                   \qquad(j\in\mathbb Z),\qquad K=4/(c\varepsilon).
                                                                    \tag{16}
\]
Indeed for the positive shifts start with the first violating \(n\), choose a witnessing \(j>0\), and skip the integers from \(n\) through \(n+j-1\).
Repeat on the remaining violations in increasing order.
The decreases of \(s\) on the disjoint intervals sum to at most \(q/(c\Lambda)\), so at most \(q/(cK)\) integers are skipped.
For negative shifts run the same argument from right to left.

Fix a frequency satisfying (16) and abbreviate \(d=d(n)\).
For \(0<\rho<1\) fixed put \(M=\lfloor\rho\sqrt{\Lambda}/d\rfloor\).
Then \(M\to\infty\) and \(M/q\to0\) uniformly since \(c\Lambda/q<d\le M_0\).
For \(|u|\le4M\) monotonicity and (16) at \(\pm4M\) give
\[
        |d(n+u)-d|\le 8 K M d^2/\Lambda
\]
eventually, using \(4KMd/\Lambda=o(1)\).
Integrating yields
\[
       \mathbb E_{p(n)} e^{\pm 4M(t_\alpha-d)}
          =\frac{Z(n\pm4M)}{Z(n)} e^{\mp4Md}
                       \le \exp(32 K\rho^2).
\]
For \(Y_\alpha=M(t_\alpha-d)\), adding the two bounds and using \(\cosh x\ge1+x^2/2\) gives
\[
             \mathbb E Y_\alpha^2\ll_K \rho^2,\qquad
             \mathbb E e^{4|Y_\alpha|}\ll_K1 .                     \tag{17}
\]

<a id="local"></a>
### Local cancellation

For real \(v\) define the shifted Fejér kernel
\[
      F_{M,v}(\varphi)=\sum_{|j|<M}(1-|j|/M)e^{jv+ij\varphi}.
\]
It is the product of \(\sum_{j=0}^{M-1} e^{jv+ij\varphi}\) and \(\sum_{j=0}^{M-1} e^{-jv-ij\varphi}\), divided by \(M\).
By orthogonality and Cauchy–Schwarz,
\[
    \|F_{M,v}\|_1\le e^{2M|v|},\qquad
    \|F_{M,v}-F_{M,0}\|_1\le 2 M |v|e^{2M|v|}.
\]
For the second bound subtract one factor at a time and use \(|e^{jv}-1|\le M|v| e^{M|v|}\).
Write \(F_M=F_{M,0}\), a nonnegative function of integral one.

Convolve \(e^{-in\theta}\,d\sigma(\theta)\) with \(F_{M,-d}\) and divide by \(Z(n)\).
By (14) and (15) the \(L^1\) norm is \(o(1)\) since \(Md\le\rho\sqrt\Lambda\).
All tested indices \(n+j\) are in the range of (15) eventually, so this convolution after division equals
\[
        \sum_I p_\alpha(n)\xi_\alpha(n)
                        F_{M,t_\alpha-d}(\varphi-\theta_\alpha).
\]
By the difference bound and (17) the cost to replace every kernel by \(F_M\) in \(L^1\) is at most
\(2\mathbb E(|Y_\alpha|e^{2|Y_\alpha|})\ll_K\rho\).

Take \(T\ge1\) fixed.
Keep only points with \(|Y_\alpha|\le T\) and truncate each remaining translated kernel to \(|\varphi-\theta_\alpha|_{2\pi}\le T/M\).
By (17) and the geometric sum bound \(F_M(\varphi)\le \pi^2/(M|\varphi|_{2\pi}^2)\) off zero, the cost is \(O_K(T^{-2})+O(1/T)\).
The truncated sum therefore has \(L^1\) norm \(O_K(\rho+1/T)+o(1)\).
Call a retained point unmatched if no retained point within angle \(2T/M\) satisfies the phase inequality in (13) with it.
Wherever an unmatched point contributes, project the sum onto its phase.
Every term projects to at least half its modulus, since all contributing points are within \(2T/M\) of that point.
Thus the norm of the sum controls half the integral of the sum of the moduli of all unmatched terms.
Each truncated kernel has integral at least \(1-O(1/T)\).
Consequently the unmatched points together with those discarded have probability \(O_K(\rho+1/T)+o(1)\).
Choose \(\rho\) small and \(T\) large in terms of \(K,\varepsilon\).
All matched pairs have both depths within \(T/M=o(d)\) of \(d\), and their combined distance in (13) is at most \(4T/M\).
This proves (13).

<a id="arcs"></a>
### A consequence for short arcs

If the angles of \(I\) lie on a bounded number \(m\) of arcs of radius \(B_0/q\), then (13) forces points of opposite signs of \(w_\alpha\) at the stated distance, with a constant allowed to depend on \(m,B_0\).
To see this, choose \(Q=\lfloor q/(16(1+B_0))\rfloor\), and let \(\phi_j\) be the arc centers.
For \(0\le h\le Q\) assign the vector of angles \(h\phi_j\bmod 2\pi\) to one of \(16^m\) equal boxes of side \(2\pi/16\).
By Cauchy–Schwarz at least \(Q^2/(4\cdot16^m)\) unordered pairs lie in the same box eventually.
Each positive difference \(n\) occurs at most \(Q\) times, so at least \(Q/(8\cdot16^m)\) different such \(n\) are at least \(Q/(8\cdot16^m)\).
For these \(n\), every \(|n\theta_\alpha|_{2\pi}\le\pi/8+1/16<\pi/6\).
Take \(\delta,\varepsilon\) sufficiently small in (13) that one such \(n\) is in range and nonexceptional.
Two equal signs then cannot meet the phase inequality.
In particular, if some real direction gives only one sign on those arcs, divergence is impossible.

The same opposite-sign conclusion holds for arbitrarily many arcs of radius \(B_0/q\) if points in distinct arcs have angular separation at least \(\kappa\min(t_\alpha,t_\gamma)\) for fixed \(\kappa>0\).
Indeed choose \(0<\delta<\min(1/8,\pi/(16(1+B_0)))\) and \(\varepsilon<\delta/2\).
There is a nonexceptional \(n\in[\delta q,2\delta q]\).
The distance in (13) forces the two points into the same arc eventually.
The phases before multiplying by the signs then differ in angle by at most \(4\delta B_0<\pi/3\), forcing opposite signs.

The [rational example for one pair](Yin_C_G0974_v3.md#statement) does not supply two independent pairs for (8).
The argument leaves open the simultaneous occurrence of (11)–(13) for small positive measures.
It also leaves open how to supply a suitable relation from an arbitrary shrinking polynomial and how to continue the [three-line proof](Yin_C_G0345_v1036.md#increase) in rank three.

## Assessment history

### Decision neighbors

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:27 |
| status | proved |
| reason | I accept the single-direction criterion, the simple-root estimate and the conclusions on nearby points. The common sum forces the lower bound for each real direction before frequency selection. The resulting neighbors can be reused and the assertions concern a set of large mass at most frequencies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Growth criterion](#statement) | All hypotheses, moving direction and deletions, (1)–(2), both examples, all real scales and the necessary conclusions (11)–(13) with their consequences. |
| argument | [Common sum](#difference) | (3)–(6), scalars, radii, multiplicities, pole costs and both derivative identities. |
| argument | [Real directions](#directions) | (7)–(9), both product differences, pivot kernel and uniform segment bound. |
| argument | [Growth proof](#proof) | (10), signed real weights, cutoff, recurrence, ordered limits and passage to the normalized height. |
| argument | [Consequences](#consequences) | (11)–(12), arbitrary bounded deletion, disjoint pairs, zero measure and all simple-root weights. |
| argument | [Neighbor assertion](#neighbors) | (13), fixed parameters, moving directions, exceptional frequencies, mass and reuse. |
| argument | [Mass and interpolation](#large) | (14)–(15), power mean, omitted terms, phases, correction and total variation. |
| argument | [Depth variation](#variation) | (16)–(17), arbitrary shifts, integer exceptions, floor and uniform exponential moments. |
| argument | [Cancellation](#local) | Shifted kernels, interior frequencies, replacement, truncation, projection and relative distance. |
| argument | [Short arcs](#arcs) | Both choices of good integers, opposite signs and the remaining limitations. |
| dependency | [Four-term estimate](Yin_C_G0974_v1.md#test) | Ranks, integral minors, radial monotonicity and bounded height for bounded final pivot. |
| dependency | [Radial proof](Yin_C_G0974_v1.md#determinant) | Omitted-column estimate, dilation and iteration proving (1). |
| dependency | [Two pairs](Yin_C_G0974_v2.md#pairs) | Signs, equal shifts within pairs, common sum and both contact orders. |
| dependency | [Propagation](Yin_C_G0974_v2.md#propagation) | Bounded measure, doubling, fixed dilation and positive lower fraction in (6). |
| dependency | [Harmonic limits](Yin_C_G0974_v2.md#windows) | Initial scalar, integrable errors and multiplicity alternatives for (10). |
| dependency | [Transfer](Yin_C_G0974_v2.md#combine) | Half-disk estimate, overlap and absorption with the dilation fixed. |
| dependency | [Growth above the last pivot](Yin_C_G0974_v2.md#bounded) | Maximization and the estimate following (13) before imposing a bound on the measure times the pivot. |
| support | [Two separate costs](Yin_C_G0974_v2.md#exterior) | Comparison with (14) and the contradiction in (15). |
| dependency | [Reflected coefficients](Yin_C_G0974_v2.md#frequencies) | (16)–(17), strict frequency range, constants, disk error and interpolation. |
| dependency | [Exceptional points](Yin_C_G0974_v2.md#recurrence) | (18), distinct active points, inactive bands, shifted indices and dyadic sums. |
| dependency | [Poisson tail](Yin_C_G0974_v2.md#tail) | Fixed cutoff ratio, decay and order of the three limits. |
| dependency | [Reflection](Yin_C_G0917_v86.md#reflection) | Center values, boundary modulus, interior factors and cancellations. |
| dependency | [Poisson extension](Yin_C_G0917_v86.md#outer) | Boundary factors by radial approximation and the analytic kernel. |
| dependency | [Derivative](Yin_C_G0917_v100.md#dilation) | First absolute moment of the reflected derivative at the scaled radius. |
| dependency | [Five groups](Yin_C_G0917_v79.md#actual) | Two radial ranges, conjugation, signs and constants at zero. |
| dependency | [Euler derivative](Yin_C_G0917_v94.md#real-weights) | Rational sum, exponents, scaling and integrability of the positive logarithm. |
| dependency | [Logarithmic integral](Yin_C_G0917_v94.md#green) | Only (7) for dilated linear factors with signs. |
| dependency | [Shallow terms](Yin_C_G0917_v95.md#cutoff) | Individual Poisson interpolation on the two frequency signs in (3). |
| dependency | [Smooth multipliers](Yin_C_G0917_v25.md#interpolation) | Kernel estimate by second differences and convolution against complex measures. |
| dependency | [Variance](Yin_C_G0917_v124.md#variation) | Differentiation of positive exponential weights with the scale absorbed into the depths. |
| support | [Disjoint matching](Yin_C_G0917_v75.md#statement) | Comparison with opposite-sign pairs under the integral root and measure hypotheses. |
| support | [Rational example](Yin_C_G0974_v3.md#statement) | Comparison with one rational pair only. |
| support | [Three-line hypothesis](Yin_C_G0345_v1036.md#statement) | Full-support rational relation on three polynomials for comparison. |
| support | [Rank increase](Yin_C_G0345_v1036.md#increase) | Scope of the three-line continuation only. |
| dependency | [Mahler convention](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1, probability normalization, natural logarithms and monomials. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), center after monomial removal, pole signs and circle roots. |
| support | [Omitted columns](../audits/literature/BM86/Yin_U001.md#minimal-relation) | Sections 2–3, method for the minimal relation on each pair and its difference. |
| dependency | [Poisson kernel](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Pages 12–15, unit mass and continuous harmonic reproduction before radial passage. |
| review | [R2661](../audits/reviews/Yin_R_G2661_v1.md#finding) | Isolated independent review of the entire result, including the two arc tests, real weights, choice of frequencies and all direct inputs. |

## Current assessment

[Selected decision](#decision-neighbors)
