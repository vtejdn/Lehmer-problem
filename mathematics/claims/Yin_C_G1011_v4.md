---
author: Yin
---

# An almost scalar input for integral finite free products near the trace interval

<a id="origin"></a>
## The multiplicative construction

On 31 December 2026 UTC I developed this argument for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [finite multiplication proposal](../strategies/Yin_S_G0075.md#mechanism) asks whether two monic integral polynomials can produce small positive total logarithmic Mahler measure after the reciprocal lift.
I adapted the [integral limit argument for addition](Yin_C_G1003_v2.md#integer) to multiplication.
The earlier argument was [adopted for the additive problem](Yin_C_G1003_v2.md#decision-almost-scalar-input) after [R2963](../audits/reviews/Yin_R_G2963_v1.md#finding).
Here the upper endpoint constrains two positive atoms, while the behavior at zero depends on the two ranks.
After a reduction to multiplication by a law on zero and one, the two endpoints determine a rational change of variable.
A prime dividing many of the binomial denominators excludes the remaining pair of laws.

<a id="statement"></a>
## Concentration at a positive integer

Fix \(0<\delta\le1\).
Let \(p,q\in\mathbb Z[X]\) be monic of degree \(n\ge1\), with nonnegative real root lists \(a,b\) of length \(n\), counted with multiplicity.
Let \(r,s\) be the respective numbers of positive roots and suppose
\[
                        \delta n\le r\le s\le n .
\]
Write \(e_j\) for the ordinary elementary symmetric polynomial, with \(e_0=1\).
Use the [symmetric multiplicative convolution of MSS15, arXiv v2, Definition 1.4, p. 3, (4)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions),
\[
 F(X)=X^{n-r}f(X),\qquad
 f(X)=\sum_{j=0}^r(-1)^j\frac{e_j(a)e_j(b)}{\binom nj}X^{r-j}.          \tag{1}
\]
The roots of \(f\) are positive.
On every sequence with \(n\to\infty\), \(f\in\mathbb Z[X]\) and \(\max\{x:f(x)=0\}\le4+o(1)\), one has
\[
 \boxed{\quad \max_{\substack{H\in\{p,q\}\\ k\in\mathbb Z_{>0}}}
                     \operatorname{ord}_k H=n-o(n).\quad}               \tag{2}
\]
The maximizing input and integer may vary with \(n\).
There is no a priori bound on the input roots.

We also describe the obstruction before imposing all the coefficient divisibilities.
For this description retain the integral inputs, rank bounds and upper bound on the output roots.
Take simultaneous weak limits \(\lambda,\rho,\sigma\) of the empirical root probabilities of \(p,q,F\), respectively, counting zeros in all three laws.
Assume that \(\sigma\) is a sum of point masses and a nonnegative multiple of the probability
\[
        d\mathcal A(x)=\frac{dx}{\pi\sqrt{x(4-x)}}\quad(0<x<4).
\]
Integrality of \(f\) implies this assumption.
If neither input limit is a point mass, there are positive integers \(A,B\) with
\[
 \lambda=\tfrac12(\delta_0+\delta_A),\qquad
 \rho=\tfrac12(\delta_0+\delta_B),\qquad
 (A,B)\in\{(1,4),(2,2),(4,1)\},\qquad
 \sigma=\tfrac12(\delta_0+\mathcal A),                               \tag{3}
\]
where \(\delta_x\) denotes unit mass at \(x\).
For \(0<\delta\le1/2\) all three pairs occur with integral inputs and rational outputs when integrality of \(f\) is dropped.

<a id="bounds"></a>
## Root bounds for the original lists

For a uniform permutation \(\pi\) of the \(n\) positions,
\[
                 F(X)=\mathbb E_\pi\prod_{i=1}^n(X-a_i b_{\pi(i)}).
\]
Indeed the image of any fixed set of \(j\) positions is uniform over the \(\binom nj\) sets of that size.
The coefficient of \(X^{n-1}\) and the nonzero coefficient at \(X^{n-r}\) give the exact mean and rank formulas
\[
 \frac1n\sum_{F(x)=0}x=\bar a\,\bar b,\qquad
 \frac1r\sum_{f(x)=0}x=\frac nr\bar a\,\bar b,\qquad
 \operatorname{ord}_0 F=n-r,                                        \tag{4}
\]
where \(\bar a=n^{-1}\sum_i a_i\) and likewise for \(\bar b\).

We need real roots even when varying one entry of \(a\) through all real values with \(b_j\ge0\).
For a fixed \(X\) in the upper half-plane, the permutation average is symmetric and affine in each entry of \(a\), with diagonal \(Q(t)=\prod_j(X-b_jt)\).
Its finite zeros lie in the open upper half-plane.
This is the setting of [Grace, Walsh and Szegő as stated in BBL09, arXiv v2, Theorem 4.6, p. 23](../audits/literature/BBL09/readme.md#disk-coincidence).
Indeed a disk with center \(-\mathrm i R\) and radius \(R+\epsilon\) contains the given finite real list for large \(R\) and avoids the zeros if \(\epsilon>0\) is below their imaginary parts.
I checked the statement for convex disks, including total degree less than \(n\), and give the needed nonvanishing argument directly.

With \(k\) slots still free let \(Q\) denote their current diagonal.
Specializing one slot at a real \(u\) gives the new diagonal
\[
                   Q_1(t)=Q(t)+(u-t)Q'(t)/k
\]
by symmetry of the \(k\) partial derivatives there.
Suppose \(Q\) is nonzero throughout the closed lower half-plane.
Then \(R(v)=v^k Q(u+1/v)\) has degree \(k\) with leading coefficient \(Q(u)\), and its zeros lie in the open lower half-plane or at zero.
For nonzero \(v\) in the closed upper half-plane, \(R'(v)/R(v)\) has strictly negative imaginary part if there is any zero in the open lower half-plane, by summing the reciprocals of the differences.
If all zeros are zero the quotient is \(k/v\).
Since \(R'(v)=k v^{k-1}Q_1(u+1/v)\) and \(Q_1(u)=Q(u)\), the new diagonal has the same nonvanishing property.
Iteration proves the permutation average is nonzero at this \(X\).
The coefficients are real, so the resulting polynomial has only real roots.
With both lists nonnegative, the products in the average all have the same strict sign at any negative \(X\).
This proves the nonnegative root assertion of [MSS15, Theorem 1.6, p. 4](../audits/literature/MSS15/Yin_U001.md#mss15-u001) in our setting, and (4) gives positivity for \(f\).

For \(n>1\), varying one entry of \(a\) gives \(F_t=F_0-tB_0\) with \(B_0\) of degree \(n-1\) and leading coefficient \(\bar b>0\).
Apply the [real pencil argument of C1003 v2](Yin_C_G1003_v2.md#bounds) with monic polynomial \(B_0/\bar b\) and parameter \(t\bar b\).
In detail, \(B_0\) has real roots by the limit of \(-F_t/t\) as \(t\to+\infty\), using [Sha23, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) on a small circle about any putative nonreal root.
The quotient \(F_0/B_0\) avoids real values in the upper half-plane by real-rootedness of every \(F_t\) and is asymptotic to \(X/\bar b\) at infinity, so it maps that half-plane into itself.
Thus \(F_t/B_0\) has nonnegative derivative to the right of the largest zero of \(B_0\), by taking the boundary limit of its imaginary part divided by the height.
If that zero lay strictly beyond the largest root of \(F_t\), the quotient would tend to positive infinity from its right, contradicting monotonicity.
Hence \(B_0\) is nonnegative at the largest root of \(F_t\).
Increasing \(t\) makes the new polynomial nonpositive there and cannot decrease its largest root.
For \(n=1\) monotonicity follows from (1).

Setting every entry of \(a\) except \(a_i\) to zero now gives the first of the bounds
\[
              \operatorname{maxroot} F\ge a_i\bar b,\qquad
              \operatorname{maxroot} F\ge b_j\bar a ,                              \tag{5}
\]
where \(\operatorname{maxroot} F\) denotes the largest root.
The second follows by interchanging the lists.
After removing the powers of \(X\) from the two input polynomials, the absolute constant terms are the products of the positive entries of the respective lists and are positive integers.
The arithmetic and geometric mean inequality gives \(\bar a\ge r/n\) and \(\bar b\ge s/n\).
Thus all three lists lie in a fixed \([0,C]\), with \(C>4\), for large \(n\).

<a id="atoms"></a>
## Exact roots and masses at zero

Pass to simultaneous weak limits as in the [bounded list argument of C1003 v2](Yin_C_G1003_v2.md#integer), with \(r/n\to\alpha\), \(s/n\to\beta\).
For example, the increasing empirical quantile functions have a subsequence converging at every rational argument in \((0,1)\), and monotonicity gives convergence at every continuity point of the limiting quantile.
The exceptional set is countable.
Bounded convergence gives the required limits.

For every fixed real \(x\), the proportion of roots exactly at \(x\) in a bounded monic integral list converges to the limiting mass at \(x\).
To see this, factor over \(\mathbb Q\) into monic irreducibles, which are integral by the [primitive product rule of Hun74, Lemma III.6.11](../audits/literature/Hun74/readme.md#primitive-products).
If \(b_0\) roots of a factor of degree \(l\) lie in an interval of length \(0<d<1\), its nonzero integral discriminant gives
\[
 b_0(b_0-1)\log(1/d)\le l(l-1)\log C .
\]
Thus factors of degree above \(N\) contribute at most \(1/N+\sqrt{\log C/\log(1/d)}\) of the full probability to that interval.
For bounded degrees there are finitely many possible factors by the coefficient bounds.
Given \(\epsilon>0\), first choose \(N\) large and then \(d\) small so that the displayed proportion bound is below \(\epsilon\) and an interval about \(x\) contains no other roots from degrees at most \(N\).
Integrate a continuous function supported there, between zero and one and equal to one at \(x\).
Its finite integrals differ from the exact proportion at \(x\) by at most \(\epsilon\), and its limiting integral tends to the mass at \(x\) as the interval shrinks.
This proves the assertion.
In particular every atom is an algebraic integer and all its conjugates occur with that same mass, by the equal multiplicities in each polynomial.

Even for rational output, the positive roots have product \(e_r(a)e_r(b)/\binom nr\ge 2^{-n}\), since both numerator factors are positive integers.
If \(k\) of them are at most \(d<1\), their full product is at most \(d^k C^n\).
Hence \(k/n\le\log(2C)/\log(1/d)\), excluding any extra limiting mass at zero by the same continuous function argument.
In particular
\[
 \lambda(\{0\})=1-\alpha,\qquad
 \rho(\{0\})=1-\beta,\qquad
 \sigma(\{0\})=1-\alpha,\qquad
 m_1(\sigma)=m_1(\lambda)m_1(\rho),                                  \tag{6}
\]
where \(m_1(\eta)=\int x\,d\eta(x)\).
The last identity follows from (4) and boundedness.

<a id="integral"></a>
## Integral lists with limiting support in the trace interval

We use a consequence of integrality for any of the bounded lists with limiting law \(\eta\) supported on \([0,4]\).
It allows a vanishing fraction of entries to remain a fixed distance above four.
We claim that
\[
                  \eta=c_\eta\mathcal A+\eta_{\mathrm{at}},\qquad
                  0\le c_\eta\le1,                                  \tag{7}
\]
where \(\eta_{\mathrm{at}}\) is a countable sum of positive point masses, possibly empty.
For integral \(F\) this already follows from [C1003 v2, (5)](Yin_C_G1003_v2.md#integer) applied to \(F(X+2)\).
For the inputs we extend its discriminant estimate as follows.

Let \(e(x)=0\) on \([0,4]\) and \(e(x)=\operatorname{arcosh}((x-2)/2)\) for \(x>4\).
The average of this continuous function tends to zero.
For an irreducible monic factor \(W\) of degree \(l>1\) write \(E(W)\) for the mean of \(e\) on its roots.
The monic integral lift \(Z^lW(2+Z+Z^{-1})\) has \(L=2l\) distinct nonzero roots \(z_i\), since \(W\) avoids both branch values.
The mean of \(\epsilon_i=\bigl|\log |z_i|\bigr|\) is \(E(W)\) by the quadratic formula.
Put \(w_i=z_i/\max(1,|z_i|)^2\).
For \(i\ne j\) and \(0<s_0<1\), the [pointwise reflected distance calculation of C904 v341](Yin_C_G0904_v341.md#arcs) gives
\[
 |1-s_0 w_i\overline{w_j}|
       \ge\sqrt{s_0}\,|z_i-z_j|\exp(-\epsilon_i-\epsilon_j).
\]
Indeed \(|1-w_i\overline{w_j}|\) is at least \(|z_i-z_j|/(\max(1,|z_i|)\max(1,|z_j|))\), with equality for opposite sides of the circle.
On the same side the quotient is \(|w_i-w_j|\), so the assertion follows from \(|1-u\overline v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\) in the disk.
For smoothing use \(|1-s_0 t|^2-s_0|1-t|^2=(1-s_0)(1-s_0|t|^2)\).
The off-diagonal sum of \(\log|z_i-z_j|\) is nonnegative by the discriminant of the lift.
Expanding the negative logarithm of the smoothed modulus and bounding the diagonal terms gives
\[
 \sum_{h\ge1}\frac{s_0^h}{h}
         \left|\frac1L\sum_i w_i^h\right|^2
 \le \frac{\log(1/(1-s_0))}{L}+2E(W)-\tfrac12\log s_0 .
\]
When \(l\to\infty\) and \(E(W)\to0\), take the limit superior and then \(s_0\uparrow1\) to obtain vanishing of every fixed positive moment.
Replacing \(w_i^h\) by \((z_i/|z_i|)^h\) costs at most \(hE(W)\) on average, and conjugation handles negative exponents.
The moduli and their reciprocals are uniformly bounded in terms of \(C\).
Thus for fixed integral \(h\) the mean absolute difference between \(z_i^h\) and its phase power is \(O_{C,h}(E(W))\).
The moments of \(2+z_i+z_i^{-1}\) converge to those of \(2+2\cos\theta\) for uniform \(\theta\) on \([0,2\pi]\), whose density by substitution is that of \(\mathcal A\).
Each root of \(W\) occurs twice.
[Uniform polynomial approximation on a compact interval](../audits/literature/Enc26/readme.md#uniform), after rescaling \([0,C]\), gives weak convergence.

For each continuous test function and tolerance \(\epsilon>0\), the preceding sequential conclusion bounds the error of replacing a factor's law by \(\mathcal A\) by \(\epsilon\) whenever \(l>N\) and \(E(W)\le1/N\), for some \(N\) and all larger cutoffs.
Otherwise one could choose a violating sequence.
For fixed \(N\) the total degree fraction from factors with \(E(W)>1/N\), counting repetitions, tends to zero since it is at most \(N\) times the mean of \(e\).
The finitely many possible factors of degree at most \(N\) have limiting weights by the exact root argument.
Taking the limit and then increasing \(N\) proves (7) with the remaining mass on \(\mathcal A\).

We now assume the output decomposition (7) and two input limits that are not point masses.
Write \(c=c_\sigma\).
For later use the Cauchy transform \(G_\eta(z)=\int(z-x)^{-1}\,d\eta(x)\) has the [AP16 convention](../audits/literature/AP16/Yin_U001.md#transforms), and
\[
 J(u)=2+u+u^{-1},\qquad
 G_{\mathcal A}(J(u))=\frac{u}{1-u^2}\quad(0<|u|<1).                  \tag{8}
\]
Indeed expand the two geometric series in \(u/((1-u e^{\mathrm i\theta})(1-u e^{-\mathrm i\theta}))\) and average the constant Fourier term.
In particular \(G_{\mathcal A}(x)=1/\sqrt{x(x-4)}\) for \(x>4\) and \(G_{\mathcal A}(-t)=-1/\sqrt{t(t+4)}\) for \(t>0\).

<a id="inverse"></a>
## The coefficient limit on the negative axis

For a compactly supported law \(\eta\) on \([0,\infty)\) of positive mean define
\[
 D_\eta(z)=zG_\eta(z)=1+\int\frac{x}{z-x}\,d\eta(x),\qquad
 M_\eta(z)=\frac{D_\eta(z)}{D_\eta(z)-1},\qquad
 h_\eta(z)=\frac{M_\eta(z)}z .
\]
For \(y\in(\eta(\{0\}),1)\) let \(d_\eta(y)>0\) solve \(D_\eta(-d_\eta(y))=y\).
The integrand \(t/(t+x)\) has positive mean derivative for \(t>0\) and limiting means \(\eta(\{0\})\) and one at the ends, so this inverse exists and is real analytic.
We shall prove
\[
 d_\sigma(y)=\frac{1-y}{y}d_\lambda(y)d_\rho(y)
                   \quad(1-\alpha<y<1).                              \tag{9}
\]

For attribution I checked the definitions, equation (2.5) and the subordination statements (1)–(3) in [Zho15, arXiv:1211.3160v3, §2.2, printed and PDF p. 4](../literature/pdf/Zho15--arxiv-v3.pdf#page=4), including the rendered page.
For a law \(\mu\ne\delta_0\) on the nonnegative half-line, Zhong's definitions give \(\psi_\mu(1/z)=D_\mu(z)-1\) and \(\eta_\mu(1/z)=1/M_\mu(z)\).
At \(z=-d_\mu(y)\) the latter equals \(v=(y-1)/y\), giving \(\Sigma_\mu(v)=\eta_\mu^{-1}(v)/v=y/((1-y)d_\mu(y))\).
Thus (9) is the corresponding product law in these variables.
The source describes free convolution and cites the subordination results.
I use it for the conventions and comparison only, without invoking those results or their proofs.
The derivation below uses (1) directly.

Fix \(0<u<\alpha\).
For each of our three lists \(x_1,\ldots,x_n\) with limit \(\eta\), put \(t_\eta=1/d_\eta(1-u)\), so \(\int t_\eta x/(1+t_\eta x)\,d\eta(x)=u\).
For \(j_n=\lfloor un\rfloor\) we have
\[
 \lim_{n\to\infty}\frac1n\log e_{j_n}(x)
       =\int\log(1+t_\eta x)\,d\eta(x)-u\log t_\eta .                 \tag{10}
\]
To see this, take independent Bernoulli variables with success probabilities \(t_\eta x_i/(1+t_\eta x_i)\).
The probability that their sum is \(j\) is \(e_j(x)t_\eta^j/\prod_i(1+t_\eta x_i)\).
The sum has mean \(un+o(n)\) and variance at most \(n/4\).
The probability of deviation at least \(\sqrt n\) from its mean is at most \(1/4\) by the second moment.
Hence some index at distance \(o(n)\) from \(j_n\) has probability at least \(3/(4(n+1))\).
Choose \(b_0,\epsilon>0\) such that at least \((u+\epsilon)n\) entries exceed \(b_0\) for all large \(n\), using (6) and weak convergence.
At every intervening index \(j\), summing over \(j\)-element sets and one extra entry gives
\[
 \frac{b_0((u+\epsilon)n-j)}{j+1}
        \le\frac{e_{j+1}(x)}{e_j(x)}
        \le\frac{nC}{j+1}.
\]
Thus the successive probability ratios are bounded above and away from zero.
The probability at \(j_n\) has logarithm \(o(n)\), proving (10) by weak convergence.

For the constant list of ones, \(e_j=\binom nj\) and \(t=u/(1-u)\).
By (1) the output limit in (10) is the sum of the input limits minus this last limit for the constant list.
Differentiate this equality of functions of \(u\).
The terms involving \(t_\eta'\) cancel by the defining integral, leaving derivative \(-\log t_\eta\) for each law.
Thus \(t_\sigma=t_\lambda t_\rho(1-u)/u\), proving (9).

For comparison, [AFPU24, arXiv:2408.09337v2, Definition 6.1 and Proposition 6.7](../audits/literature/AFPU24/Yin_U001.md#ratios) use \(\widetilde e_k=e_k/\binom nk\) and \(S_P^{(n)}(-k/n)=\widetilde e_{k-1}(P)/\widetilde e_k(P)\) for a monic polynomial \(P\) of degree \(n\) with nonnegative roots and at least \(k\) positive ones.
Here the input zero multiplicities are \(n-r,n-s\), so the common range is \(1\le k\le r\).
Formula (1) gives \(\widetilde e_k(F)=\widetilde e_k(p)\widetilde e_k(q)\) throughout this range and at zero, yielding the stated finite product identity for the ratios.
In [AFPU24, §2.4.3, Theorem 1.1 and Proposition 7.8](../audits/literature/AFPU24/Yin_U001.md#negative), the forward convergence result identifies the limit of such ratios under weak convergence along increasing degrees for \(k/n\to u\) in the interior range \(0<u<1-\eta(\{0\})\).
By (6) the three laws differ from \(\delta_0\) and their common range is \(0<u<\alpha\).
With \(\Psi_\eta(\zeta)=\int\zeta x/(1-\zeta x)\,d\eta(x)\) and \(S_\eta(v)=(1+v)\Psi_\eta^{-1}(v)/v\), the substitution \(v=-u\) gives \(\Psi_\eta(-t_\eta)=-u\) and \(S_\eta(-u)=(1-u)t_\eta/u\).
Thus the relation obtained by differentiating (10) agrees exactly with \(S_\sigma(-u)=S_\lambda(-u)S_\rho(-u)\).
I checked the definitions and statements on pp. 3, 9, 21, 23 and 28 of that preprint and the finite cancellation on p. 23.
This comparison supplies attribution only.
My reading covered the indicated statements and selected calculations, with the full convergence proof outside its scope.
The endpoint arguments below are separate.

<a id="sector"></a>
## The analytic branches in the upper half-plane

Write \(\eta_1=\lambda,\ \eta_2=\rho\).
For \(z\) in the upper half-plane we prove existence of analytic functions \(\omega_i(z)\) satisfying
\[
 \begin{split}
 D_{\eta_1}(\omega_1)=D_{\eta_2}(\omega_2)&=D_\sigma(z),\\
 \omega_1\omega_2&=zM_\sigma(z),\\
 \arg z<\arg\omega_i&<\pi .
 \end{split}                                                         \tag{11}
\]
Use arguments in \((0,\pi]\) on the upper half-plane and the negative real axis.
The functions \(h_{\eta_i}\) are analytic off \([0,\infty)\), since \(D_{\eta_i}-1\) has strictly negative imaginary part in the upper half-plane, is negative on the negative axis and respects conjugation.
For either input \(\eta\), and \(\Im w>0\),
\[
 \Im(1/G_\eta(w))
    =\Im w\,\frac{\int|w-t|^{-2}\,d\eta(t)}{|G_\eta(w)|^2}>\Im w .
\]
The strict inequality follows because the kernel is nonconstant under a law with at least two support points.
Hence \(h_\eta(w)=1/(w-1/G_\eta(w))\) has positive imaginary part.
So does \(M_\eta(w)=1+1/(D_\eta(w)-1)\).
Since \(M_\eta(w)=w h_\eta(w)\), we get \(0<\arg h_\eta(w)<\pi-\arg w\).
On the negative axis \(h_\eta\) is positive.

Fix \(z\) with \(\theta=\arg z\in(0,\pi)\) and write \(T_i(w)=z h_{\eta_i}(w)\).
Each \(T_i\) maps the sector \(S=\{w\ne0:\theta\le\arg w\le\pi\}\) to itself.
The angle of the image is strictly between \(\theta\) and \(\pi\) except on the negative ray, where it equals \(\theta\).
The two moduli \(|T_i(w)|\) have a common positive lower bound on \(S\).
Indeed the arguments of the reciprocals \(1/(w-t)\) for \(0\le t\le C\) lie in an interval of width at most \(\pi-\theta\).
Projection onto its middle direction gives
\[
                  |G_\eta(w)|\ge\frac{\sin(\theta/2)}{|w|+C}.
\]
Thus \(w-1/G_\eta(w)\) is bounded on bounded parts of \(S\), including near zero.
At infinity \(h_\eta(w)\to1/m_1(\eta)>0\) by the convergent expansion there.
Choose \(r_->0\) strictly below the common lower bound.
On \(S\cap\{|w|\ge r_-\}\) both maps are bounded by continuity and the same expansion.
Choose \(r_+>r_-\) strictly above both upper bounds.

The maps preserve the closed annular sector \(K=S\cap\{r_-\le |w|\le r_+\}\) with strict radial inclusion.
Their composition \(T_2\circ T_1\) maps \(K\) into its interior, including at the two boundary angles.
Use the logarithm with argument in \((0,2\pi)\), so \(K\) becomes a closed rectangle.
In these coordinates the map \(\xi\mapsto\log(T_2(T_1(\exp\xi)))\) is holomorphic on a neighborhood of the rectangle since \(K\) and both images avoid the cut.
Deform it linearly to a constant in the interior.
Convexity keeps the image in the interior throughout, so the number of zeros of the identity minus the deformed map is constant with multiplicity.
Indeed at any parameter value take disjoint small closed disks about its finitely many zeros in the interior.
On the remaining compact set the difference is bounded away from zero, and on the disk boundaries the [strict disk comparison of Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) applies to all sufficiently small parameter changes.
The constant map has one simple fixed point.
Thus the composition has a unique simple fixed point \(\omega_1\) there.
Every fixed point in \(S\) belongs to \(K\) by the two modulus bounds.
Set \(\omega_2=T_1(\omega_1)\), so \(\omega_1=T_2(\omega_2)\).
Both angles are interior.
As in the [simple fixed point argument of C1003 v2](Yin_C_G1003_v2.md#analytic), simplicity gives local holomorphic dependence on \(z\) by the implicit function theorem.
Here the equation is jointly holomorphic near the fixed point, and the strict angles of both arguments persist for nearby \(z\).
Uniqueness therefore gives analytic functions on the whole upper half-plane.

To identify them, near infinity \(D_\eta(1/v)=1+m_1(\eta)v+O(v^2)\) is analytic at \(v=0\) with nonzero derivative.
Invert there for each input at value \(D_\sigma(z)\), taking the reciprocal of the inverse to obtain \(\omega_i^0(z)\).
By (6) these functions satisfy \(\omega_i^0(z)=z/m_1(\eta_{3-i})+O(1)\).
For large negative \(z\) the inverses agree with \(-d_{\eta_i}(D_\sigma(z))\) by real uniqueness.
Equation (9) gives \(\omega_1^0\omega_2^0=zM_\sigma(z)\) there and hence throughout a neighborhood of infinity by analytic identity.
Together with the common \(D\) values this gives \(\omega_2^0=T_1(\omega_1^0)\) and \(\omega_1^0=T_2(\omega_2^0)\).
For \(z=\mathrm i R\) with \(R\) large both arguments lie in the upper half-plane by their expansions.
The equations and positivity of \(\Im h_{\eta_i}\) then put both in the strict left half of that half-plane, so both belong to \(S\).
Sector uniqueness identifies them with \(\omega_i\).
Analytic continuation gives (11), and throughout this half-plane we have the exact angle identity
\[
             \arg\omega_1+\arg\omega_2=\arg z+\arg M_\sigma(z),         \tag{12}
\]
since both sums lie in \((0,2\pi)\).

<a id="positive"></a>
## Positive atoms leave positive absolutely continuous mass

Suppose \(x>0\) is an atom of \(\sigma\) of mass \(d>0\).
For \(z=x+\mathrm i y\), bounded convergence applied to \(\mathrm i y G_\sigma(z)\) gives
\[
 D_\sigma(z)\sim\frac{xd}{\mathrm i y},\qquad
 M_\sigma(z)=1+\frac{\mathrm i y}{xd}+o(y)\quad(y\downarrow0).
\]
The two arguments \(\omega_i\) stay bounded since their \(D\) values diverge and each \(D_{\eta_i}\) tends to one at infinity.
Their product tends to \(x\), so neither tends to zero along any subsequence.
By (12) their angles tend to zero.
Passing to a subsequence, we obtain
\[
 \omega_i\longrightarrow x_i>0,\quad x_1x_2=x,\qquad
 \frac{\arg\omega_i}{\arg z}\longrightarrow s_i\ge1,\quad
 s_1+s_2=1+1/d .
\]
Indeed \(\arg z\sim y/x\) and \(\arg M_\sigma(z)\sim y/(xd)\).
Multiply the common \(D\) value by \(\Im\omega_i/|\omega_i|\).
The limiting modulus is \(ds_i\), and the corresponding integrand for \(\eta_i\) has modulus at most one and tends to zero off \(x_i\).
Splitting off \(x_i\) and applying bounded convergence elsewhere yields \(\eta_i(\{x_i\})\ge ds_i\).
In particular
\[
              \lambda(\{x_1\})+\rho(\{x_2\})\ge1+d .                 \tag{13}
\]

Choose one such pair for each positive output atom.
Distinct pairs for different atoms must share a coordinate, since two disjoint pairs would require total mass greater than two from the two input probabilities.
Once two pairs share one coordinate, every further pair must share that coordinate to meet both pairs.
With a common first mass \(p_0<1\), every second mass exceeds \(1-p_0\), so only finitely many pairs occur.
For \(k\ge2\) pairs their total output mass is at most \(\beta-k(1-p_0)<p_0\le\alpha\).
A single pair has mass less than \(p_0\) because the second law is nonscalar.
With common second mass \(q_0<1\) finiteness follows in the same way, and the total for \(k\ge1\) pairs is at most \(\alpha-k(1-q_0)<\alpha\).
The positive output mass is \(\alpha>0\) by (6).
Consequently (7) for \(\sigma\) has \(c>0\) and only finitely many atoms.
This proves the required absolutely continuous contribution under the stated decomposition hypothesis.

<a id="upper"></a>
## The input maxima and their masses

Let \(A,B\) be the maxima of the supports of \(\lambda,\rho\).
Both are positive.
We first verify that the branches in (11) take real values above \(A,B\), respectively, for \(x>4\).
The boundary argument of [C1003 v2](Yin_C_G1003_v2.md#edges) requires control of the angles here.

On any compact subinterval of \(x>4\), \(D_\sigma(x)>1\) and \(M_\sigma(x)>1\) are real analytic.
At \(z=x+\mathrm i y\) with \(y\downarrow0\), \(|D_\sigma(z)-1|\) stays bounded away from zero.
Thus both \(\omega_i\) stay bounded by (11) and the expansions at infinity.
They also stay bounded away from zero by their product.
By (11) and (12) their angles lie between \(\arg z\) and \(\arg z+\arg M_\sigma(z)=O(y)\), uniformly there.
In particular \(\Im\omega_i(z)\) is bounded above and below by positive multiples of \(y\).

The derivatives are locally bounded up to this interval because the first Fourier coefficient of \(\Im\omega_i\) on the circle about \(z\) of radius \(y/2\) has modulus \(y|\omega_i'(z)|/4\) by Taylor expansion.
Apply the upper bound on a slightly larger compact subinterval.
Integrating the derivative bound gives continuous positive real boundary values.
Reflection by conjugation gives analytic continuation across the interval, since integrals on triangles crossing it vanish by splitting along the interval and using continuity to take boundary limits.
The lower angle bound and expansion at \(x\) give \(\omega_i'(x)/\omega_i(x)\ge1/x\).
Thus the real image is an open interval extending to infinity, as \(\omega_i(x)/x\) is nondecreasing.

The image misses the support of \(\eta_i\).
Indeed
\[
 \int\frac{d\eta_i(t)}{|\omega_i(z)-t|^2}
       =\frac{-\Im(D_\sigma(z)/\omega_i(z))}{\Im\omega_i(z)}=O(1)
\]
locally uniformly, since the numerator is \(O(y)\) and the denominator is bounded below by a positive multiple of \(y\).
Fatou's inequality gives this bound at the boundary.
Integrating over any compact interval of real image values \(v\) and interchanging the two nonnegative integrals shows that its interior has zero \(\eta_i\)-mass, since \(|v-t|^{-2}\) has divergent integral around \(v=t\).
It follows that \(\omega_1(x)>A\) and \(\omega_2(x)>B\).
The transform identities in (11) now hold there by continuity.

As \(x\downarrow4\), \(D=D_\sigma(x)\) diverges to positive infinity by (8) and \(c>0\), with all contributions of the same sign.
This forces \(\omega_1(x)\downarrow A,\ \omega_2(x)\downarrow B\).
Taking limits in the product gives \(AB=4\).
Put \(P=\lambda(\{A\}),\ Q=\rho(\{B\})\).
By bounded convergence from above,
\[
 D\frac{\omega_1-A}{A}\longrightarrow P,\qquad
 D\frac{\omega_2-B}{B}\longrightarrow Q,\qquad
 D\frac{x-4}{4}\longrightarrow\sigma(\{4\}).
\]
For example \((v-A)G_\lambda(v)\to P\) and \(v/A\to1\).
Multiplying \(\omega_1\omega_2/4-1=(x/4)D/(D-1)-1\) by \(D\) and expanding gives
\[
                    AB=4,\qquad P+Q=1+\sigma(\{4\}).                 \tag{14}
\]
Both \(P,Q\) are positive since neither input is a point mass.
The exact atom result makes \(A,B\) algebraic integers with all conjugates in \([0,A]\) and \([0,B]\), respectively.
Since \(B=4/A\), any embedding of \(\mathbb Q(A)\) preserves the product four.
Both images must attain their respective maxima.
Thus \(A,B\) are rational and hence positive integers, leaving the three choices in (3).

If an input maximum is one or two, its law is purely atomic by (7), since \(\mathcal A\) has positive mass above that maximum.
For maximum one, the conjugates of a nonzero atom all lie in \((0,1]\), so their positive integer product forces that atom to be one.
For maximum two, subtract one from an atom different from one.
All conjugates of the difference have modulus at most one and their product is a nonzero integer.
Hence they have modulus one, and the atom was zero or two.
Thus with maximum two the only possible values are \(0,1,2\).

<a id="lower"></a>
## The zero endpoint when both maxima equal two

Suppose \(A=B=2\).
The two input transforms are rational.
Near the upper input atoms the identities \(D=D_{\eta_i}(\omega_i)\) give
\[
 \omega_1=2+2P/D+O(D^{-2}),\qquad
 \omega_2=2+2Q/D+O(D^{-2}),
\]
since the remainder after the simple pole in each \(D_{\eta_i}\) is bounded there.
Consequently \(x=\omega_1\omega_2(D-1)/D=4+4\sigma(\{4\})/D+O(D^{-2})\) by (14).
If \(\sigma(\{4\})>0\), this implies \(D=4\sigma(\{4\})/(x-4)+O(1)\).
After subtracting that pole, the term \(c\sqrt{x/(x-4)}\) from (8) still diverges, while the finitely many other atoms give a bounded remainder.
We conclude \(\sigma(\{4\})=0\) and \(P+Q=1\).

At the other endpoint put \(y_0=1-\alpha\).
Finiteness of the positive atoms and (8) give
\[
       D_\sigma(-t)=y_0+c\sqrt{t/(t+4)}+O(t)\qquad(t\downarrow0).
\]
Hence \(d_\sigma(y)\sim4(y-y_0)^2/c^2\) as \(y\downarrow y_0\).
Each input, supported on \(0,1,2\), satisfies
\[
 D_\eta(-t)=\eta(\{0\})+
              t\int_{(0,\infty)} x^{-1}\,d\eta(x)+O(t^2)
\]
with strictly positive linear coefficient.
If \(\alpha<\beta\), then \(y_0>0\), \(d_\lambda(y)\) vanishes linearly and \(d_\rho(y)\) tends to a finite positive value at \(y_0\).
The right side of (9) vanishes linearly, a contradiction.
If \(\alpha=\beta=1\), the two inverse factors vanish linearly at zero and the factor \((1-y)/y\) has a simple pole, again giving linear vanishing.
Thus \(\alpha=\beta=t_0<1\).

Write \(U=t_0-P,\ V=t_0-Q\) for the respective masses at one.
Then \(U+V=2t_0-1<1\).
By (13) an output atom at one would require the pair \((1,1)\) with total mass exceeding one.
The only remaining possible positive atom is two, since (13) requires a product of positive input atoms.
The mean of \(\mathcal A\) is two.
Thus (6) gives
\[
                  2t_0=(2t_0-U)(2t_0-V)=2t_0+UV .
\]
Consequently one input is supported on \(\{0,2\}\).
This use of the mean includes the zero roots of the full output.

<a id="projection"></a>
## Reduction to an input on zero and one

If the maxima are one and four, the input with maximum one already has this form.
If both maxima are two, divide the input on \(\{0,2\}\) by two and multiply the other by two.
These reciprocal scalings preserve (1) by homogeneity of each \(e_j\).
They also preserve (11) upon scaling the corresponding \(\omega_i\) by the same factors, since \(D\) for the law of \(kX\) at \(kw\) equals \(D\) for the law of \(X\) at \(w\) for \(k>0\).

After interchanging the inputs as needed, denote the two laws by \(\nu\) and \(\kappa=(1-\gamma)\delta_0+\gamma\delta_1\), where \(0<\gamma<1\).
The maximum of \(\nu\) is four.
It has the form (7), either by the integral limit argument for the original input with maximum four or by its finite support in the rescaled case.
Write \(w,v_0\) for the corresponding arguments in (11).
Work first near infinity with \(D=D_\sigma(z)\).
Since \(D_\kappa(v_0)=1+\gamma/(v_0-1)\), we have \(v_0=1+\gamma/(D-1)\) and \(w=zD/(D-1+\gamma)\).
In particular
\[
 Y(z)=G_\sigma(z)-\frac{1-\gamma}{z},\qquad
 w=z+\frac{1-\gamma}{Y(z)},\qquad
 G_\nu(w)=Y(z),\qquad z=w-\frac{1-\gamma}{G_\nu(w)} .                 \tag{15}
\]
Here \(Y\) is the transform of a positive measure of mass \(\gamma\), since (6) gives \(\sigma(\{0\})\ge1-\gamma\) in either ordering.
Its decomposition consists of \(c\mathcal A\) and finitely many atoms.
Thus
\[
 Y(J(u))=R_\sigma(J(u))+c\,\frac{u}{1-u^2},
\]
where \(R_\sigma\) is rational and includes the subtraction at zero in (15).
In particular \(y(u)=Y(J(u))\) and
\[
                  W(u)=J(u)+(1-\gamma)/y(u)
\]
are rational functions with \(W(u)\sim1/(\gamma u)\) as \(u\to0\), by the mass of \(Y\).
Along the real intervals inside the disk approaching \(u=1,-1\), the values of \(J(u)\) approach \(4,0\) from outside \([0,4]\), respectively.
The absolute value of \(y(u)\) diverges at each end by (8), as every term has the same sign there.
Hence the rational continuation satisfies
\[
                         W(1)=4,\qquad W(-1)=0 .                     \tag{16}
\]

<a id="mobius"></a>
## Rational inversion at both endpoints

First \(G_\nu\) satisfies a polynomial relation in its argument.
Indeed the monomials \(W(u)^i y(u)^j\), \(0\le i,j\le N\), become polynomials of degree \(O(N)\) after multiplication by the \(2N\)-th power of a common denominator for \(W\) and \(y\).
For large \(N\) there are \((N+1)^2\) such polynomials, so linear dependence gives a nonzero polynomial \(L\) with \(L(W(u),y(u))=0\).
Since \(W\) is nonconstant, \(L\) has positive degree in its second variable.
Equation (15) and the simple pole of \(W\) at zero give \(L(w,G_\nu(w))=0\) near infinity, and analytic continuation gives the identity throughout the upper half-plane.
At any atom \(x\) of \(\nu\), \(G_\nu(x+\mathrm i t)\) diverges in modulus as \(t\downarrow0\).
Divide this identity by the highest power of \(G_\nu\) and take the limit.
The nonzero leading coefficient polynomial in \(w\) must vanish at \(x\).
Thus \(\nu\) has only finitely many atoms, and by (7)
\[
                     G_\nu=R_\nu+c_\nu G_{\mathcal A}
\]
for a rational function \(R_\nu\) and \(c_\nu\ge0\).

For \(z=J(u)\) on the branch \(u\to0\) at infinity, (8) yields the recovery formula
\[
               u=\frac12\left(z-2-\frac{c}{Y(z)-R_\sigma(z)}\right), \tag{17}
\]
since \(1/G_{\mathcal A}(J(u))=u^{-1}-u\).
If \(c_\nu>0\), write \(W(u)=J(v)\) with \(v\to0\) as \(u\to0\).
This branch exists analytically since \(1/J(v)\) has derivative one at zero.
It has \(v(0)=0\) and \(v'(0)=\gamma\).
Using (17) for \(\nu\) expresses
\[
             v=\frac12\left(W(u)-2-\frac{c_\nu}{y(u)-R_\nu(W(u))}\right)
\]
as a rational function of \(u\).
Conversely \(w=J(v)\) and \(G_\nu(w)=R_\nu(J(v))+c_\nu v/(1-v^2)\) are rational in \(v\).
Recover \(z\) and \(Y(z)\) by (15) and then \(u\) by (17), giving a rational inverse.

Two rational functions inverse as germs are inverse as rational maps, by clearing denominators.
They have degree one, since degrees multiply under composition.
For the latter fact, represent each map by a pair of homogeneous polynomials of the same degree without a common projective zero.
Substitution multiplies the degrees and leaves no common projective zero, so no factor cancels.
Thus \(v\) is a Möbius transformation.
The identity \(J(v)=W(u)\) now holds rationally, so (16) gives \(v(1)=1\) and \(v(-1)=-1\), the unique preimages of four and zero under \(J\).
Fixing these two points and zero forces the identity, since a nonidentity fractional linear map has at most two fixed points.
This contradicts \(v'(0)=\gamma<1\).

It follows that \(c_\nu=0\).
Now \(G_\nu(w)\) is rational in \(w\), so (15) followed by (17) makes \(u\) rational in \(w\).
Consequently \(W\) itself is Möbius.
Its simple pole at zero gives \(W(u)=a_*+b_*/u\), and (16) gives \(a_*=b_*=2\).
Comparison at zero yields \(\gamma=1/2\).
Substitution into (15) gives
\[
             y(u)=\frac{u}{2(1-u^2)},\qquad
             G_\nu(w)=\frac{w-2}{w(w-4)}
                     =\frac12\left(\frac1w+\frac1{w-4}\right).
\]
The germs at infinity determine compactly supported laws by expansion into moments and uniform polynomial approximation.
Thus \(\nu=(\delta_0+\delta_4)/2\) and \(\sigma=(\delta_0+\mathcal A)/2\).
Undoing the interchange and reciprocal scaling proves (3).

<a id="example"></a>
## Realization with rational coefficients

Take \(n=2m\) and the inputs \(X^m(X-A)^m,\ X^m(X-B)^m\) for any pair in (3).
The permutation formula and real-rootedness place the output roots in \([0,4]\), since every paired product is either zero or four and the average is positive above four.
To check the limiting law without assuming (7) for this output, take any weakly convergent output subsequence.
The zero and mean identities (6) and the coefficient proof of (9) use only boundedness, the rank conditions and the input hypotheses.
For \(1/2<y<1\) solving the input inverses gives
\[
 d_\lambda(y)=A\,\frac{2y-1}{2(1-y)},\qquad
 d_\rho(y)=B\,\frac{2y-1}{2(1-y)},\qquad
 d_\sigma(y)=\frac{(2y-1)^2}{y(1-y)} .
\]
Equivalently \(D_\sigma(-t)=(1+\sqrt{t/(t+4)})/2\) for \(t>0\), where \(2y-1>0\) selects the sign.
By (8) and uniqueness from the moments this is exactly the law in (3).
Every convergent subsequence gives that law and the lists are uniformly bounded, so the full sequence converges.

<a id="prime"></a>
## Exclusion of the two limiting input laws by a prime

Return to integral \(f\) and suppose both input limits are nonscalar.
By (3) and the exact atom argument each list has \(n/2+o(n)\) roots exactly at zero and \(n/2+o(n)\) exactly at its positive maximum in the limiting law.
Thus for the first list we can write
\[
 \prod_{i=1}^n(1+a_i T)=(1+AT)^m H(T),\qquad
 H(T)=\sum_{k=0}^h c_kT^k\in\mathbb Z[T],\qquad
 c_0=1,\quad m=n/2+o(n),\quad h=o(n).
\]
Indeed the remaining roots come from the monic integral quotient after removal of all exact factors \(X\) and \(X-A\).
The second list has the same description with \(B\) and possibly different multiplicities and exceptional degree.

Choose a prime \(\ell\) in \((4n/5,9n/10]\).
For all sufficiently large \(n\) this follows from [Dus10, arXiv v1, Theorem 6.11, p. 10](../audits/literature/Dus10/readme.md#weighted) by subtracting at the two arguments, both above \(2974\).
The sum of \((\log\ell)/\ell\) over that interval tends to \(\log(9/8)>0\).
I use the checked theorem statement at this scope without a new audit of its numerical estimates.

For every integer \(n/4\le j\le n/3\), \(\ell\mid\binom nj\), since \(j,n-j<\ell\le n<2\ell\).
For large \(n\) we also have \(h<j<m\) and \(m+h<\ell\) for each list.
In \(\mathbb F_\ell\) divide \(e_j(a)\) by the unit \(A^j\binom mj\) and multiply by the unit \(\prod_{i=1}^h(m-j+i)\).
In the expansion \(e_j(a)=\sum_{k=0}^h c_k A^{j-k}\binom m{j-k}\), the ratio \(\binom m{j-k}/\binom mj\) equals \(\prod_{i=0}^{k-1}(j-i)/\prod_{i=1}^k(m-j+i)\).
Thus the result is the value at \(j\) of
\[
             \sum_{k=0}^h c_k A^{-k}
                 \prod_{i=0}^{k-1}(T-i)
                 \prod_{i=k+1}^h(m-T+i).                             \tag{18}
\]
Empty products equal one.
This polynomial has degree at most \(h\) and value \(\prod_{i=1}^h(m+i)\ne0\) at zero.
Thus \(e_j(a)\) vanishes modulo \(\ell\) at most \(h\) times in this interval of distinct residues.
The same reasoning applies to \(e_j(b)\).
The two exceptional counts total \(o(n)\), while the interval has \(n/12+O(1)\) indices and lies within \(1\le j\le r\) for large \(n\).
Some index violates the [coefficient divisibility in MSS15-U001, (3)](../audits/literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators), contradicting integrality of \(f\).

If (2) fails there is a subsequence on which every positive integer has proportion at most \(1-\epsilon\) in both lists for some \(\epsilon>0\).
Pass to limits on this subsequence using (5).
A point mass would be positive by (6) and integral by exact atom inheritance and conjugacy, with exact proportion tending to one.
Thus both input limits would be nonscalar, which the prime argument just excluded.
This proves (2).

<a id="limits"></a>
## Scope for the reciprocal lift

For \(L(Z)=Z^r f(2+Z+Z^{-1})\) each root \(x\) of \(f\) supplies the factor \(Z^2-(x-2)Z+1\).
With [Den09 v1, pp. 1–2, for the integral normalization](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable root formula derived from Hay59, pp. 3–4](../audits/literature/Den09/Yin_U001.md#root-formula-scope), the total natural logarithmic measure is
\[
                     m(L)=\sum_{f(x)=0,\ x>4}
                                  \operatorname{arcosh}((x-2)/2).
\]
Indeed \(L\) is monic, the factors for \(0\le x\le4\) have both roots on the circle, and for \(x>4\) the larger root is \(\exp(\operatorname{arcosh}((x-2)/2))\).
The [centered formula and boundary argument of Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) allow unit-circle zeros.
The omitted \(n-r\) factors from \(F\) give \((Z+1)^{2(n-r)}\).
Clearing denominators by a nonzero scalar \(N\) with \(NL\) integral requires integer \(N\) by monicity and adds \(\log|N|\).
For \(|N|=1\), integrality of \(L\) recovers integrality of \(f\) by descending through the distinct leading degrees \(r+j\) of \(Z^r(2+Z+Z^{-1})^j\).

Thus a sequence of such whole integral lifts of growing degree with \(m(NL)\to0\) and the stated rank bound must satisfy (2).
The conclusion permits a growing number \(o(n)\) of exceptional input roots.
It gives no exclusion when the smaller rank fraction tends to zero and no bound for an integral factor extracted from an otherwise rational output.
The unrestricted Lehmer problem would require further arguments beyond this construction test.

## Assessment history

### Decision concentration

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:11 |
| status | proved |
| reason | I adopt (1) through (18) and the stated implication for the whole lift after R3056 and R3057. I checked the control on the original lists, the common domain of the limiting coefficient ratios, the two real endpoints, the rational inversion and the prime obstruction under small changes of the two atomic laws. The proof of the multiplicative identity uses the direct argument on the negative axis. The AFPU24 comparison supplies the established convention and convergence statement. The positive rank fractions are needed. Neither a large atom in the limit nor this theorem alone excludes every exceptional root. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v4](#statement) | For two positive rank fractions, an integral output approaching the trace interval forces one input to have almost all roots at one positive integer. The two nonscalar limit laws that survive the spectral comparison fail the finite integrality test. |
| argument | [Original lists](#bounds) | Monotonicity and a bound from the positive means. |
| argument | [Atoms](#atoms) | Exact atomic roots and the proportions of zeros. |
| argument | [Integral limits](#integral) | Arcsine and atomic components with bounded outliers. |
| argument | [Negative axis](#inverse) | Limits of the coefficient products. |
| argument | [Analytic branches](#sector) | Existence and uniqueness by continuation on an annular sector. |
| argument | [Continuous mass](#positive) | Positive output atoms and the mass left for the interval. |
| argument | [Upper endpoint](#upper) | The maximum and its input masses. |
| argument | [Lower endpoint](#lower) | The two maxima equal to two. |
| argument | [Projection](#projection) | Reduction to one law supported at zero and one. |
| argument | [Inversion](#mobius) | Rational parametrization of the interval and the inverse branches. |
| argument | [Rational examples](#example) | Spectral limits that occur before imposing integrality. |
| argument | [Arithmetic exclusion](#prime) | Common indices at a prime near the degree. |
| argument | [Scope](#limits) | The whole lift and the remaining ranges. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#integer) | Integral root laws. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#bounds) | Pencils of real rooted polynomials. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#analytic) | Analytic comparison. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#edges) | Boundary argument. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Finite symmetric multiplicative coefficients. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#mss15-u001) | Real-rootedness at the stated scope. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | Coefficient divisibility. |
| dependency | [BBL09](../audits/literature/BBL09/readme.md#disk-coincidence) | Polarization on a disk. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Zero count under perturbation. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [C904 v341](Yin_C_G0904_v341.md#arcs) | Distribution on arcs. |
| dependency | [Enc26](../audits/literature/Enc26/readme.md#uniform) | Uniform convergence on the compact domain. |
| dependency | [AP16](../audits/literature/AP16/Yin_U001.md#transforms) | Transform convention. |
| dependency | [Dus10](../audits/literature/Dus10/readme.md#weighted) | Primes in a fixed ratio interval. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| support | [AFPU24](../audits/literature/AFPU24/Yin_U001.md#ratios) | Comparison with finite coefficient ratios. |
| support | [AFPU24](../audits/literature/AFPU24/Yin_U001.md#negative) | Attribution of the limit identity obtained directly. |
| support | [R2963](../audits/reviews/Yin_R_G2963_v1.md#finding) | Review scope of the integral limit argument. |
| review | [R3056](../audits/reviews/Yin_R_G3056_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3057](../audits/reviews/Yin_R_G3057_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-concentration)
