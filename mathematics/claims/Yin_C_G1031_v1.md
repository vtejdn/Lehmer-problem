---
author: Yin
---

# Signed test functions for simultaneous powers in a spectral height inequality

<a id="origin"></a>
## Why compare the two coordinate lines?

On 1 January 2027 UTC I developed this project deduction for Sheng Yin, first as the strategy delegate and then as the proof developer, under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the common input at frequencies \(u,pu\) in OpenAI's arithmetic tensor work can turn the [discriminant deficit](Yin_C_G0933_v233.md#statement) into an obstruction to small positive measure.
This extends the [power chains of L467](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) and compares a possible input for [S12](../strategies/Yin_S_G0012.md#tensor-witt-rigidity).
The [pause at the missing joint estimate](../strategies/Yin_S_G0012.md#integer-reconstruction) remains in force.

A linear function of mean zero in reciprocal frequency preserves the full scalar contact on intervals matched by a prime power.
Its two signs can be placed on rational coordinate lines.
The resulting cost in the difference kernel is at most \(2/3\) per unit of squared order, strictly less than \(\log 2\).
This separates the two sides of the comparison at order one even after optimizing the rational targets in the range specified below.
For larger orders a separate loss comes from quadratic ramification.

<a id="input"></a>
## The external hypothesis and the expressions being compared

Use [OpenAI, Absolute spectral height inequalities on the projective line, 14 December 2026](../audits/literature/Ope26w/readme.md#edition), henceforth Ope26w.
The [inspected definitions](../audits/literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) and the [boundary of that inspection](../audits/literature/Ope26w/Yin_U001.md#audit-scope) apply throughout.
I use the local ring and pivot facts of [pp. 8–12, Lemma 2.2 and (2.5)–(2.7)](../literature/pdf/Ope26w.pdf#page=8) at that scope.

For a finite Galois extension \(E/\mathbb Q\) take the [heights and flags of p. 7](../literature/pdf/Ope26w.pdf#page=7).
The sums indexed by \(v\) run over finite places.
At each \(v\mid p\) fix an embedding \(E\hookrightarrow\mathbb C_p\) inducing \(v\) and put \(n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]\), \(\nu_v=-\log|\cdot|_v\), \(\nu_v(p)=\log p\), \(\nu_v(0)=+\infty\).
Choose a basis \(F_v,F'_v\) of rows of \(\mathbb Z^2\) and \(w_v\ge0\), with finitely many nonzero weights.
The flag is the line of \(F_v\).
For \(L\in{\rm SL}_2(\mathbb R)\) and a nonzero row \(y\in E^2\) put
\[
 h_L([y])=\frac1{[E:\mathbb Q]}\sum_{\sigma:E\hookrightarrow\mathbb C}
               \log\|\sigma(y)L\|_2-\sum_v n_v\min_i\nu_v(y_i).
\]
We write \(h_L(F)\) for the height of a primitive rational flag row \(F\), equal to \(\log\|FL\|_2\).

Let \(a\) be a compactly supported nonnegative integer step function on \((0,\infty)\), with a piecewise constant mark \(P(z)\in\mathbb P^1(E)\) wherever \(a(z)>0\).
Use finite partitions and disregard endpoints.
Put
\[
 dB(z)=dz/z,\qquad dR(z)=dz/z^2,\qquad
 B=\int a\,dB,\qquad R_j=\int a^j\,dR\quad(j=1,2).
\]
Write \(B(I),R(I)\) for the two measures of an interval.
Distribute \(a(z)dR(z)\) uniformly among the conjugates of the mark and add \(n_vw_v\) on each flag line.
Stability means that every line receives at most \((R_1+\sum_v n_vw_v)/2\), allowing equality.

At a base frequency \(1\le u<p\) the slots \(i\in\mathbb Z\) with \(a(p^iu)>0\) use the same column over Fontaine's ring \(\mathcal A=A_{\rm inf}\), shifted as in [Ope26w (2.1)](../literature/pdf/Ope26w.pdf#page=8).
Write \(\theta_i=\theta\varphi^i\), \(\xi_i=\varphi^{-i}\xi\), \(\xi=p-\langle p\rangle\), where \(\varphi\) is Frobenius, \(\theta\) is evaluation and brackets denote multiplicative lifts using compatible roots.
Then \(\ker\theta_i=\xi_i\mathcal A\).
In flag coordinates the two column entries belong to \(T_{uw_v/2}\mathcal A,T_{-uw_v/2}\mathcal A\), respectively, with \(\nu_v(\theta_i T_q)=p^i q\) for bracket shifts \(q\) in the value group.
Use the continuous extension of the pivots at real shifts.
At slot \(i\) lift a marked row \(\lambda_i\) with minimum entry valuation zero algebraically to \(\mathcal A[1/p]/(\xi_i^{a(p^iu)})\).
The pivot \(m_{i,j}\) is the minimum valuation of a nonzero output \(\theta_i(\lambda_i y/\xi_i^j)\) on the common kernel of the earlier readings, with \(j=0,\ldots,a(p^iu)-1\) in order within this slot.
Only the sum weighted as below needs to be independent of the interleaving.
Use [Ope26w (2.2)](../literature/pdf/Ope26w.pdf#page=8) and write
\[
 \begin{aligned}
 C_p^0(f)&=(\log p)\sum_{k\ge1}\int f(z)f(z/p^k)\,dR(z),
 & C^0(f)&=\sum_p C_p^0(f),\\
 D_v^0&=\int_{[1,p)}\sum_i p^{-i}\sum_j m_{i,j}\,dR(u),
 & G_v&=D_v^0-\tfrac12 C_p^0(a).
 \end{aligned}
\]
The scalar expression also makes sense for the real functions used below.
Compact support away from zero bounds all contributing prime powers.

In [Ope26w (2.3)–(2.4), pp. 8–9](../literature/pdf/Ope26w.pdf#page=9) put \(\Gamma_0=\gamma_{\rm Euler}+\log(2\pi)\) and
\[
 H_0(T)=\frac{T\log T-(T-1)\log(T-1)}{T-1}.
\]
On a partition into intervals \(I\) of constant positive order and mark write \(T_I=\sup I/\inf I\).
Let \(\epsilon_{IJ}=1\) for equal marks and \(-1\) otherwise.
Let \(\eta(z,z')=-1\) if \(P(z')=cP(z)\) for every complex conjugation on \(E\), and \(+1\) otherwise.
Set
\[
 \begin{aligned}
 C_P(a)&=\tfrac12\sum_I a_I^2 R(I)(H_0(T_I)-\Gamma_0)
       -\tfrac12\sum_{\{I,J\}}\epsilon_{IJ}a_Ia_J
                      \int_{I\times J}\frac{dB(z)dB(z')}{|z-z'|},\\
 D_P(a)&=\tfrac14\iint \eta(z,z')a(z)a(z')
                               \frac{dB(z)dB(z')}{z+z'},\\
 A_P(a)&=C_P(a)+D_P(a),\\
 \mathcal D&=\int a(z)h_L(P(z))\,dR(z)+\tfrac12 A_P(a)
                       -\sum_v n_v\bigl(G_v-w_vh_L(F_v)\bigr).
 \end{aligned}                                                        \tag{1}
\]
The pair sum counts each unordered pair of distinct intervals once and the double integral uses the full square.
Write \(C(f)\) for the difference form with all \(\epsilon_{IJ}=1\), and \(D_+(f)\) for the reflection form with positive sign, using the indicated real function in both factors.

**Rational hypothesis.**
Assume [Ope26w, Theorem 2.1, p. 9](../literature/pdf/Ope26w.pdf#page=9), namely \(\mathcal D\ge0\), only for the following two classes over \(\mathbb Q\) with \(L=I_2\) and the coordinate lines.
In the first class the marks on the two lines have equal total \(R\)-mass with orders included and all weights vanish.
In the second class all marks lie on the first line and all positive flag weights lie on the second line with sum \(R_1\).
Both classes are stable.
We require the printed reflection signs.
The global proof through Parts II–IV remains unverified here.
The argument below uses no instance of the global inequality on the algebraic powers being tested.

<a id="statement"></a>
## Power intervals and lower bounds for the difference

Take a nonempty finite set \(\mathcal N\subset\mathbb Z_{>0}\), \(N=\max\mathcal N\), a bounded interval \(I=[u_0,u_1)\) with \(0<u_0<u_1\) and pairwise disjoint intervals \(I_n=nI\) for \(n\in\mathcal N\).
Take order \(a_n\ge1\) on \(I_n\) and zero elsewhere.
Write \(A=\sum_n a_n\), \(R_n'=R(I_n)=R(I)/n\), so \(R_j=\sum_n a_n^j R_n'\) and \(B=A\log(u_1/u_0)\).
Define
\[
 C_{\rm mis}=\sum_p\sum_{k\ge1}(\log p)
       \sum_{\substack{m,n\in\mathcal N\\m\ne p^kn}}
             a_m a_n R(I_m\cap p^k I_n).
\]
Call the intervals aligned if \(C_{\rm mis}=0\).
The following comparisons of the forms and of \(\mathcal D\) assume the rational hypothesis above.

For one constant mark on each \(I_n\), with these marks pairwise distinct, we have
\[
 \boxed{\quad C_P(a)\ge C^0(a)-\tfrac23R_2-4C_{\rm mis}.\quad}        \tag{2}
\]
There is no bound on the ratio between the largest and smallest frequencies.
In particular \(u_1/u_0\le 1+1/N\) suffices for disjointness and alignment.

For the applications let \(Q\) run through any sequence of [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) of degree \(d\) and positive measure \(\mu=m(Q)\to0\).
A record attains the least positive logarithmic measure among integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
We use natural logarithms and the [integral normalization of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) and gives
\[
 m\left(c\prod_i(X-z_i)\right)=\log|c|+\sum_i\log\max(1,|z_i|),
                 \qquad c\ne0,
\]
with multiplicities, including roots on the circle and at zero.
By the cited record argument we may pass to the tail where \(Q\) is monic, irreducible and reciprocal of degree \(d=2g\to\infty\), with nontorsion unit root \(\alpha\) of full degree under every positive power.
Use the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) and the [primitive minimum convention](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so \(h(\alpha)=\mu/d\).
Take \(E\) finite Galois containing \(\alpha\).
Allow independent choices
\[
 P_n=[1:x_n],\qquad x_n=\epsilon_n\alpha^{\tau_n n},
      \qquad \epsilon_n,\tau_n\in\{1,-1\},\qquad P|_{I_n}=P_n.
\]
Write \(H=R_1^{-1}\sum_n a_n R_n' h_L(P_n)\), \(b=\tfrac12\log 2\).
All assertions on a sequence apply for sufficiently late records.
Every parameter may vary subject to the given conditions.

**First layers.**
For \(a_n=1\) throughout, zero weights and \(L=I_2\), we have
\[
 \mathcal D\ge \tfrac12D_+(a)+(b-\tfrac13)R_1-2C_{\rm mis},
                    \qquad b-\tfrac13>0.01324 .                     \tag{3}
\]
This requires no bound on \(N\).
For arbitrary \(L\) and arbitrary stable rational flags and weights, suppose
\[
                   N\mu/d\longrightarrow0.                         \tag{4}
\]
If there are at least two intervals and all orders are one, either a flag of positive weight has height at most \(-B/2\), in which case \(\mathcal D\ge D_+(a)>0\), or
\[
 \mathcal D\ge \tfrac12D_+(a)+(b-\tfrac13-o(1))R_1-2C_{\rm mis}.     \tag{5}
\]
In particular the difference is positive for aligned intervals or more generally when \(C_{\rm mis}=o(R_1)\).

**Higher orders.**
Let \(T\) be the monic minimal polynomial of \(\alpha+\alpha^{-1}\), of degree \(g\) by [the inverse pairing in C995 v3](Yin_C_G0995_v3.md#statement).
Use the [polynomial discriminant](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) and put
\[
 \mathcal P=\{p\text{ odd prime}:\operatorname{ord}_p(\operatorname{disc}T)=1\},
 \qquad S(T)=\frac1g\sum_{p\in\mathcal P}\log p,\qquad
 S_*=\min_{n\in\mathcal N}\frac1g
      \sum_{\substack{p\in\mathcal P\\p\nmid nT(2)T(-2)}}\log p .
\]
For arbitrary orders, zero weights and any \(L\) we have
\[
 \boxed{\quad
 \mathcal D\ge\tfrac12 D_+(a)+(H-\tfrac13)R_1
             +(\tfrac12 S_*-\tfrac13)(R_2-R_1)-2C_{\rm mis}.
 \quad}                                                               \tag{6}
\]
Suppose \(S_*\ge2/3\) and \(C_{\rm mis}=o(R_1)\).
Then (6) is positive at \(L=I_2\) since \(H\ge b\).
Under (4) it is positive for every \(L\) since \(H\ge b-o(1)\) uniformly over \(L\).
Under (4) we also have \(S_*=S(T)-o(1)\), so \(\liminf S(T)>2/3\) suffices for the condition on \(S_*\).

For arbitrary stable rational flags and weights and any \(L\), assume (4) and
\[
                3\max_n a_n\le A,\qquad S_*\ge4/3.                  \tag{7}
\]
A flag of positive weight and height at most \(-B/2\) again gives \(\mathcal D\ge D_+(a)\).
In all other cases
\[
 \mathcal D\ge\tfrac12 D_+(a)+(c_0-o(1))R_1-2C_{\rm mis},
 \qquad c_0=\frac{\log5}{12}+\frac12\log(6/5)-\frac29>0.00305 .      \tag{8}
\]
The errors in (5) and (8) tend to zero uniformly in the orders, flags, weights, intervals and metrics along every sequence satisfying the indicated hypotheses.
In particular the thresholds apply to unbounded orders with the stated restrictions.
The [two-slot computation](#slots) below is a separate local identity independent of the rational hypothesis.

<a id="signs"></a>
## A signed comparison using rational marks

For a compactly supported rational step function \(f\) with \(\int f\,dR=0\) use the positive and negative parts \(f_+,f_-\) as orders on the first and second coordinate lines respectively.
Clear denominators by a common factor and divide the comparison by its square.
The lines have equal mass, zero height and zero weights.
In each column every earlier request multiplies the remaining scalar basis by its kernel generator.
At the current slot division cancels exactly the factors from that slot.
At slots \(i\ne j\) the contact is
\[
             p^{-i}\nu_v(\theta_i\xi_j)=p^{-\max(i,j)}\log p
\]
by [Ope26w (2.5), p. 10](../literature/pdf/Ope26w.pdf#page=10).
Thus the [scalar calculation on p. 11](../literature/pdf/Ope26w.pdf#page=11) gives the sum of the two pivot contributions at \(p\) as \(C_p^0(f_+)+C_p^0(f_-)\).
Subtracting \(C_p^0(|f|)/2\) leaves \(C_p^0(f)/2\).
The sign of the difference interaction is the product of the two signs of \(f\), and the reflection sign is its negative since both lines are rational.
The first rational comparison therefore gives
\[
              C^0(f)\le C(f)-D_+(f)\le C(f).                         \tag{9}
\]
Indeed in reciprocal coordinates \(s=1/z,\ t=1/z'\) the two measures with their kernels become \(ds\,dt/|s-t|\) and \(ds\,dt/(s+t)\).
The identity \(1/(s+t)=\int_0^\infty e^{-r s}e^{-r t}\,dr\) writes the positive-sign reflection integral as an integral of squares, with absolute integrability by compact support away from zero.

We also need the [second rational comparison used in (3.10), p. 18](../literature/pdf/Ope26w.pdf#page=18).
Use the constant first coordinate mark and give the second coordinate line weight \(R_1\) at one prime.
Each line has mass \(R_1\).
All readings use the negatively shifted column, which adds \(-zw_v/2\) at each layer at frequency \(z\).
The sum of gains is \((C^0(a)-BR_1)/2\).
The difference and reflection signs are now \(+1,-1\), respectively.
Consequently
\[
                    C^0(a)-BR_1\le C(a)-D_+(a).                    \tag{10}
\]

<a id="interval"></a>
## The cost on one interval

Write \(J_n=[l_n,h_n]\) for the reciprocal interval of \(I_n\), ignoring the choice of included endpoint.
On \(J_n\) prescribe
\[
 f(1/s)=a_n q\left(\frac{s-l_n}{h_n-l_n}\right),
          \qquad q(x)=\sqrt3(2x-1),\quad 0\le x\le1,
\]
and take \(f=0\) off the support.
Each interval has mean zero and the mean of \(q^2\) is one.

We compute the limit of \(C(f)\) from step functions.
On one reciprocal interval \(J=[l,h]\) let \(C_J(g)\) include only its internal terms for the function \(g\) in the \(s\) variable.
For step functions the [completion of squares in C147 v244](Yin_C_G0147_v244.md#kernels) on this interval reads
\[
 \begin{split}
 2C_J(g)={}&\int_l^h\left(\log s-\Gamma_0-
                \tfrac12\log((s-l)(h-s))\right)g(s)^2\,ds\\
 &+\tfrac12\int_{l<s<t<h}\frac{(g(s)-g(t))^2}{t-s}\,ds\,dt .
 \end{split}                                                         \tag{11}
\]
For the constants, a cell \([c,d']\) of length \(r\) contributes the diagonal coefficient
\(\int_c^{d'}(1+\log s-\log r-\Gamma_0)\,ds\) in twice the form by the [subdivision formula on p. 9](../literature/pdf/Ope26w.pdf#page=9).
Completing each pair product subtracts half the integral on this cell of \(\log((s-l)(h-s)/((s-c)(d'-s)))\).
Since \(\int_c^{d'}\log(s-c)\,ds=\int_c^{d'}\log(d'-s)\,ds=r(\log r-1)\), the remaining coefficient is the first integrand in (11).
This computation allows touching cells.

Approximate \(q\) on \(M\) equal cells by its midpoint values with \(\sqrt3\) replaced by a rational tending to \(\sqrt3\).
These choices give zero mean on every \(J_n\) exactly and are uniformly bounded.
The integrable endpoint logarithms in (11) allow passage to the limit.
In unit interval coordinates and for \(y-x\ge1/M\), the difference of the step values is \(O(y-x)\) uniformly, so the second integrand there is bounded by a constant times \(y-x\).
At smaller distances only adjacent cells can give a nonzero difference, of size \(O(1/M)\).
The integral of \(1/(y-x)\) over an adjacent pair is \(2\log 2/M\), so this part is \(O(M^{-2})\) in total.
Between distinct intervals the kernel is integrable even for touching endpoints by the same adjacent-interval calculation.
The scalar contact integrals converge by bounded convergence, with finitely many prime powers for each fixed profile.
Thus (9) passes to this \(f\) with (11) for its internal terms.

For \(g(s)=q((s-l)/(h-l))\), compare (11) with \(g=1\) and divide by \(h-l\).
The constant terms cancel.
The change from \(\log s\) is nonpositive.
Indeed the average of \(\log(l+(h-l)x)\) and its reflection is increasing on \([0,1/2]\), whereas \(q(x)^2-1\) decreases there with mean zero.
Their covariance is nonpositive by integrating the products of their differences at two independent arguments.
By symmetry the change from the endpoint logarithms is
\[
       \int_0^1(12x^2-12x+2)(-\log x)\,dx
                =12/9-12/4+2=1/3 .
\]
The second term in (11) changes by
\(6\int_{0<x<y<1}(y-x)\,dx\,dy=1\).
Dividing by two gives \(C_J(g)-C_J(1)\le 2(h-l)/3\).

<a id="pairs"></a>
## Interactions between intervals and the prime sum

For two distinct reciprocal intervals use coordinates \(x,y\in[0,1]\) running outward from their facing endpoints.
The left interval reverses orientation, so the two normalized functions have product \(-3(1-2x)(1-2y)\).
Writing \(D\ge0\) for the gap and \(a',b'>0\) for the lengths, we need
\[
 3\int_0^1\int_0^1\frac{(1-2x)(1-2y)}{D+a'x+b'y}\,dx\,dy
 \le \int_0^1\int_0^1\frac{dx\,dy}{D+a'x+b'y}.                      \tag{12}
\]
Indeed the different marks give a positive pair contribution to \(C_P\) in (1).

On \(0<y<x<1\) set \(y=rx\).
For fixed \(0\le r\le1\) the weight \(w(x)=x/(D+(a'+b'r)x)\) is increasing and concave in the weak sense, constant for \(D=0\) after taking the right limit at zero.
We have
\[
           (1-2x)(1-2rx)=(1-r)(1-2x)+r(1-2x)^2 .
\]
The weighted mean of \(1-2x\) is at most zero by monotonicity.
For the square we may symmetrize the weight, whose symmetrization is increasing on \([0,1/2]\) by concavity.
The square is decreasing there, so its weighted mean is at most its unweighted mean \(1/3\).
This gives (12) on this triangle, and exchanging the two variables and lengths gives the other triangle.
The diagonal and the possible singular corner have measure zero.
Summing (11) and (12) with the actual orders yields \(C(f)\le C_P(a)+2R_2/3\).

For \(z\in I_m\) with \(z/p^k\in I_n\) and \(m=p^kn\), the two normalized reciprocal coordinates coincide.
The whole interval \(I_m\) contributes and the integral of the product is \(a_ma_n R_m'\) because \(q\) has mean square one.
On every other overlap the product is at least \(-3a_ma_n\).
Hence \(C^0(f)\ge C^0(a)-4C_{\rm mis}\), proving (2) by (9).

If \(u_1/u_0\le1+1/N\), any distinct positive integers \(m,p^kn\) with \(m\le N\) have ratio of the larger to the smaller at least \(1+1/N\).
This proves alignment and the same argument gives disjointness.
For the complete set \(1,\ldots,N\) with \(N\ge2\), disjointness allows \(u_1/u_0\le N/(N-1)\).
Any unmatched overlap then has \(p^kn>N\), since the intervals at indices through \(N\) are disjoint.
If \(m<N\) or \(p^kn\ge N+2\), the larger to smaller ratio is at least \(N/(N-1)\), including equality when \(N=2,\ m=2,\ p^kn=4\).
Only \(m=N,\ p^kn=N+1\) remains.
At order one the sum of \(\log p\) over prime powers dividing \(N+1\) is \(\log(N+1)\), giving
\[
       C_{\rm mis}\le R_N'\log(N+1)=o(R_1)\qquad(N\to\infty).        \tag{13}
\]

<a id="marks"></a>
## Signs, masses and the comparison of the two kernels

The absolute exponents are different at different intervals, and each \(x_n\) has height \(n\mu/d\).
Thus the marks are distinct, and conjugation cannot take one to another.
A mark fixed by every complex conjugation would be totally real.
As \(\mathbb Q(x_n)=\mathbb Q(\alpha)\), this would force every embedding of \(\alpha\) to be real.
To exclude this, let \(t_i=\log|\alpha_i|\) over all conjugates.
Their mean absolute value is \(2\mu/d\) by the unit property.
If all conjugates were real, then
\[
 |\alpha_i^2-1|\le 2|t_i|e^{2|t_i|},\qquad
 0\le\frac1d\log|\mathrm N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha^2-1)|
            \le\log(4\mu/d)+4\mu/d
\]
by the arithmetic and geometric mean inequality.
The norm is a nonzero integer and the upper bound is eventually negative.
Thus \(\eta=+1\) throughout.
Since each orbit has \(d\) elements, every line receives at most \(R_1/d\) from marks and rational lines receive none.
Stability at zero weights follows, and at positive weights it suffices to check the flag masses.

In particular \(A_P=C_P+D_+(a)\), with \(D_+(a)>0\).
The positive difference interactions give \(C_P\ge C(a)\).
Combining (2) and (10) gives
\[
 \begin{split}
 \tfrac12(A_P-C^0(a))&\ge \tfrac12 D_+(a)-R_1 M-2C_{\rm mis},\\
 Y&=B/2,\qquad X=(R_2-R_1)/R_1,\qquad
 M=\min\{Y,(1+X)/3\}.
 \end{split}                                                         \tag{14}
\]
In fact (10) alone gives \(\tfrac12(A_P-C^0(a))\ge D_+(a)-YR_1\).
Here \(X\ge0\) by integrality of the orders.

<a id="pivots"></a>
## Separating the slots and attaining the scalar contact

Use the [separation estimate (2.7), p. 12](../literature/pdf/Ope26w.pdf#page=12) with a separate group for each active slot.
For \(z=p^i u\) let \(V_{n,v}(z)\) denote the sum of isolated pivots on \(I_n\), counted against \(dR(z)\).
Transport the slot by \(\varphi^i\) to evaluation \(\theta\), giving shifts \(\pm zw_v/2\).
The discount \(p^{-i}\) is already in \(dR(p^iu)=p^{-i}dR(u)\).
Over distinct slots the extra pivot sum is at most \(C_p^0(a)\), since one can multiply a column attaining an isolated pivot by the kernel generator for every earlier layer at another slot.
Each pair then occurs just once by (2.5).
It follows that
\[
           G_v\le \tfrac12 C_p^0(a)+
                        \sum_n\int_{I_n}V_{n,v}(z)\,dR(z).           \tag{15}
\]
For \(F=F_v\) put \(c_{n,v}(F)=\nu_v(\det(F,(1,x_n)))\ge0\).
These numbers are finite since \(x_n\) is nonrational.
In the basis \(F,F'_v\) the coefficient of the second row has valuation \(c=c_{n,v}(F)\) and at least one coefficient is a unit.
With \(x=zw_v\) the least value on the two shifted columns in the first layer is \(m=\min(x,c)-x/2\).
For \(c=0\) use the second column, and for \(c>0\) the first coefficient is a unit.
Multiplication by \(\xi^j\) gives the same upper bound for layer \(j\) on this isolated slot, as in the [column argument on p. 17](../literature/pdf/Ope26w.pdf#page=17).
Thus \(V_{n,v}\le a_nm\), with equality for \(a_n=1\).
These bounds extend from shifts in the value group to arbitrary shifts by Lemma 2.2.

For aligned intervals, \(a_n=1,\ x_n=\alpha^n,\ w_v=0\), the upper bound in (15) is attained at every \(v\).
At a fixed \(u\) with active slots let \(i_0\) be the least slot and \(n_0\) its label.
Every later label is \(n_0p^{i-i_0}\).
The column \((-\varphi^{-i_0}\langle\alpha^{n_0}\rangle,1)^t\) has zero output under all value readings because the evaluations of its first coordinate are the negatives of the prescribed powers.
With the first coordinate column it forms a basis.
Each reading multiplies the remaining first column by \(\xi_i\), giving the scalar contacts exactly, even at ramified places.
Thus \(\sum_v n_vG_v=C^0(a)/2\), using \(\sum_{v\mid p}n_v=1\).
We only need the upper bound for general signed powers.

For \(L=I_2\), the inequality \(1+|z|^2\ge2|z|\) and the unit product imply \(h_L(P_n)\ge b\).
At zero weights \(V_{n,v}\le0\), proving (3) from (2) and (15).

<a id="slots"></a>
## Two adjacent slots with orders two and one

The local calculation concerns exactly the two active slots \(0,1\) at \(1\le u<p\), with weights zero, and marks \([1:y],[1:y^p]\) of orders \(2,1\) respectively, for an algebraic local unit \(y\).
Use the [first-order convention of Ope26w, pp. 1, 8 and 10](../audits/literature/Ope26w/Yin_U001.md#first-order-ring).
Set \(Z_0=\langle y\rangle\), \(\partial y=\theta((\widetilde y-Z_0)/\xi)\) for the algebraic lift modulo \(\xi^2\), and \(\kappa=(\log p)/p\).
The gain density with respect to \(dR(u)\) is
\[
                        \min\{\kappa,\nu_v(\partial y)\}.             \tag{16}
\]
Indeed read the two zeroth layers first.
Their weighted sum is \(\kappa\), leaving the basis \((\xi_0\xi_1,0)^t,(-Z_0,1)^t\).
After division by \(\xi_0\) the last layer on these columns gives \(\theta(\xi_1)\) and \(\partial y\).
The scalar subtraction is \(2\kappa/2\), proving (16).
The calculation with these columns also proves independence of the bracket choice after truncation at \(\kappa\).
For example \(Z_0+\xi\) is another integral representative at zero, but at slot one the added term evaluates to \(p-p^p\ne0\).

Suppose \(\mathbb Q_p(y)\) is unramified and let \(\sigma\) be its automorphism inducing \(t\mapsto t^p\) on residues.
The [unramified lifts in JT26b-U001](../audits/literature/JT26b/Yin_U001.md#comparison) give \(U\in\mathcal A\) lifting \(y\) algebraically, with \(\theta_1 U=\sigma y\).
Indeed the chosen roots of unity of order prime to \(p\) lift multiplicatively, Frobenius raises these lifts to their \(p\)-th powers, and the two maps fix \(\mathbb Z_p\).
For \(Z=(U-Z_0)/\xi\in\mathcal A\) we have
\[
   \theta Z=\partial y,\qquad
   \theta_1 Z=\frac{\sigma y-y^p}{p-p^p},\qquad
   \min\{\kappa,\nu_v(\theta Z)\}
       =\min\{\kappa,p^{-1}\nu_v(\theta_1 Z)\}.
\]
The last equality follows by truncating the [reduction formula on p. 10](../literature/pdf/Ope26w.pdf#page=10) at \(\kappa\) for slots zero and one.
The numerator is divisible by \(p\) in the unramified integer ring and the denominator has valuation \(\log p\), including at two.
Thus the gain is \(\kappa\) if \(\sigma y\equiv y^p\bmod p^2\) in that ring and zero otherwise.
For a ramified coordinate with \(j_v(y)=(-\nu_v(\partial y))_+>0\) it is exactly \(-j_v(y)\).
For a ramified coordinate of zero charge (16) gives the truncation in \([0,\kappa]\).
No summation of these individual two-slot gains is assumed in a longer chain.

<a id="simple"></a>
## The four roots above a simple prime of the trace discriminant

Inverse pairing gives \(Q(Z)=Z^g T(Z+Z^{-1})\) because different inverse pairs have different traces.
Fix \(p\in\mathcal P\) with \(p\nmid T(2)T(-2)\).
Use the [simple-prime calculation of C995 v3, (12)](Yin_C_G0995_v3.md#simple).
There is a single double residue root of \(T\), with all other roots simple, and the two trace roots above it are \((A_0\pm r)/2\) with \(A_0\in\mathbb Z_p,\ r^2=pU_0,\ U_0\in\mathbb Z_p^\times\).
This part of the argument uses only the polynomial discriminant of valuation one.

Write \(w\) for one of these two roots.
Its residue differs from \(2,-2\).
Consequently \(Z^2-wZ+1\) has two different residue roots.
Over a finite unramified field \(M_0\) containing lifts of those residues, both lift in \(M_0(r)\) by the [simple-root case of Con26e, Theorem 9.1](../audits/literature/Con26e/Yin_U001.md#con26e-u001), used at its accepted statement scope.
One may take \(M_0=\mathbb Q_p\) or adjoin a root of a monic lift of the irreducible residue quadratic, giving residue degree two and hence an unramified quadratic field.
Indeed the residue of \(w\) is defined over \(\mathbb F_p\) since \(p\) is odd and \(w\equiv A_0/2\).
The lift condition holds in the complete field since the polynomial value has positive valuation at a residue representative and the derivative is a unit.

Write a lifted root as \(z=z_0+z_1 r\).
Both coefficients in \(M_0\) are integral because the two terms have valuations in disjoint classes modulo \(\log p\).
The automorphism \(\iota\) over \(M_0\) sending \(r\) to \(-r\) preserves the residue of \(z\).
The identity
\[
                 w-\iota w=(z-\iota z)(1-1/(z\,\iota z))
\]
has a unit second factor since the residue of \(z\) differs from its inverse.
Since \(w-\iota w=\pm r\) and \(z-\iota z=2z_1r\), the coefficient \(z_1\) is a unit.
For \(p\nmid n\), the difference quotient of the \(n\)-th powers at \(z,\iota z\) reduces to \(n z^{n-1}\), a unit.
Inversion divides the difference by a unit up to sign.
Consequently every one of the four original roots above the two traces gives a signed power of the form
\[
     y=z'_0+\pi,\qquad z'_0\in\mathcal O_{M_0},\qquad
     \pi^2=p d_1,\quad d_1\in\mathcal O_{M_0}^\times,\qquad
     \delta=\nu_v(2\pi)=\tfrac12\log p.                              \tag{17}
\]
Among embeddings of \(E\) into \(\overline{\mathbb Q}_p\) the fraction sending \(\alpha\) to these four roots is \(4/d\).
The property of belonging to this pair of trace roots is invariant under the local Galois group.
The fraction therefore equals the sum of \(n_v\) over the affected places by the [embedding count of C995 v3, (3)](Yin_C_G0995_v3.md#local).
Indeed each place accounts for \([E_v:\mathbb Q_p]\) embeddings and each original root for \([E:\mathbb Q]/d\).

<a id="quadratic"></a>
## The isolated pivots in a shifted rational basis

For a slot as in (17) of order \(a_*\), put \(x=zw_v\) with \(z\) the frequency, \(F=F_v\), \(c=\nu_v(\det(F,(1,y)))\).
I claim
\[
                V\le \frac{a_*}{2}\min(x,c)
                       -\frac{\delta}{2}a_*(a_*-1).                 \tag{18}
\]
Here \(V\) is the isolated sum used in (15).
At zero shift this uses the [quadratic computation of C147 v244, (10)](Yin_C_G0147_v244.md#quadratic).
We give the change needed for a rational flag with possibly positive \(c\).

Use the same extension of \(\mathcal A\) as in that computation, with unramified constants lifted as above,
\[
 \mathcal S=\mathcal A[D]/(D^2-pd_1),\qquad
 \theta_\pm(D)=\pm\pi,\qquad \xi_\pm=D\mp\langle\pi\rangle.
\]
Both evaluations restrict to \(\theta\) on \(\mathcal A\).
Their kernels are generated by \(\xi_\pm\), and \(\xi=\xi_\pm w_\pm\) with \(\nu_v(\theta_\pm w_\pm)=\delta\).
Indeed \(pd_1-\langle\pi\rangle^2=\xi_+\xi_-\) is divisible by \(\xi\) in \(\mathcal A\) and its quotient is a unit since both reductions have tilt valuation \(\log p\).
Quotienting by either generator therefore gives \(\mathcal O_{\mathbb C_p}\), and evaluation of the opposite generator gives \(\pm2\pi\).
The generators are regular since their product is regular on the free \(\mathcal A\)-module \(\mathcal S\).

Write \((U_\pm,V_\pm)\) for the coefficients of \((1,z'_0\pm D)\) in the integral flag basis.
At its own evaluation each row gives the coefficients of \((1,y)\).
For value-group shifts let \(T_x'=T_{x/2}\) and use the inverse bracket for the opposite shift.
The bracket is invertible modulo each \(\xi_\pm^{a_*}\) after inverting \(p\), since its evaluation is nonzero and the evaluation ideal in the quotient is nilpotent.
The two rows on unshifted input coordinates are
\((U_\pm T_x',V_\pm/T_x')\).
The basis change is unimodular and the shifts are common to the two signs.

We use the interchange and simultaneous reading argument of [C147 v244](Yin_C_G0147_v244.md#quadratic).
For clarity, the following facts verify its applicability after the basis change.
The rows are nonzero at their evaluations, and multiplying a column by the requisite powers of the two regular generators supplies a nonzero output for each new request.
The ring \(\mathcal S\) is local since its reduction over the residue field of \(\mathcal A\) is given by \(D^2=0\) and it is finite integral over \(\mathcal A\).
An entry evaluating to a unit is a unit.
Thus, after dividing the output row on a free kernel by a nonzero entry of least valuation, we can lift the row and clear one entry by a change of basis.
The pivot column is multiplied by its generator to obtain a basis of the next kernel.
For two available readings at opposite signs, let \(U,W\) be lifts of the two normalized output rows.
Clearing the first row shows that the increment of the second pivot is the lesser of \(\delta\) and the valuation of \(\det(U,W)\) at the second evaluation.
The two evaluations of every element of \(\mathcal S\) differ by an integral multiple of \(2\pi\), so this minimum is symmetric.
The common kernel is unchanged by interchange, proving invariance of the sum \(V'\) of the pivots for the two signs.

Read both signs at each layer \(i=0,\ldots,a_*-1\).
In the basis \(1,D\) the inputs before this layer consist of two independent copies of the original scalar kernel.
In fact the two scalar outputs at layer \(i\) map to the joint outputs by the matrix
\[
 \operatorname{diag}((\theta_+ w_+)^i,(\theta_- w_-)^i)
                      \begin{pmatrix}1&\pi\\1&-\pi\end{pmatrix}.
\]
The algebraic lifts agree in the respective thickenings by uniqueness, since both evaluated points are \(y\).
Division changes the parameter by the indicated powers, and the common shifts and rational basis commute with the change of coefficients.
The matrix is invertible over \(\mathbb C_p\), proving the kernel assertion inductively from the initial two copies.
The scalar images independently fill the same fractional principal ideal over \(\mathcal O_{\mathbb C_p}\) by surjectivity of evaluation.
If the scalar pivot is \(m_i\), the first row gives valuation \(m_i+i\delta\).
On its kernel the two scalar values have the form \((-\pi v,v)\) with \(v\) arbitrary in that ideal, so the second row gives valuation \(m_i+(i+1)\delta\).
Thus the pair adds the determinant valuation \((2i+1)\delta\) to twice the scalar pivot.
Summing gives \(V'=2V+\delta a_*^2\).

Now read all positive layers first.
At layer \(i\) a coordinate column times \(\xi_+^i\) costs at most \(m=\min(x,c)-x/2\).
For the negative layer \(i\) use the column
\[
                 \xi_-^i\binom{-V_+}{U_+(T_x')^2}.
\]
It kills the positive row identically and is integral since \(x\ge0\).
After division by \(\xi_-^i\) the negative output is the evaluation of \(T_x'(U_+V_- - U_-V_+)\).
The determinant is \(\pm2D\) by unimodularity, so the valuation is \(x/2+\delta\).
It follows that \(2V+\delta a_*^2\le a_*(m+x/2+\delta)\), proving (18).
Continuity of the original scalar pivots gives the real shifts as well.

<a id="sum"></a>
## Summing the local bounds and measuring the discarded primes

For \(0\le\lambda\le1\) set
\[
 b_\lambda=(1+\lambda)/2,\qquad
 E_{\lambda,v}=\sum_n a_n\int_{I_n}
     \left(b_\lambda\min(zw_v,c_{n,v}(F_v))-\lambda zw_v/2\right)dR(z).
\]
On each affected slot use \(\lambda\) times the column bound \(a_nm\) plus \(1-\lambda\) times (18).
On every other slot the same expression with the quadratic deduction omitted still bounds \(a_nm\) from above, since \(zw_v\ge\min(zw_v,c)\).
For each \(n\), the sum of the local \(\delta\) from (17) with place weights is at least \(S_*\), since \((4/d)(\log p)/2=(\log p)/g\) for each retained prime.
Using (15) we obtain
\[
 \begin{split}
 \sum_v n_v(G_v-w_vh_L(F_v))
 &\le \tfrac12 C^0(a)-\frac{1-\lambda}{2}S_*(R_2-R_1)+U_\lambda,\\
 U_\lambda&=\sum_v n_v(E_{\lambda,v}-w_vh_L(F_v)).
 \end{split}                                                         \tag{19}
\]
In particular at zero weights we may use \(\lambda=0\) and \(U_0=0\).
Together with (2) this gives (6) exactly.

For \(h_0=\mu/d\) define the nondecreasing function
\[
              \omega(t)=\inf_{j\ge2,\ j\in\mathbb Z}
                          \left(\frac{\log j}{j-1}+\frac{j+1}{3}t\right).
\]
It tends to zero as \(t\downarrow0\) by first fixing \(j\) and then increasing it.
For every nontorsion unit \(y\) the [complete norm bound of C345 v730, (1)](Yin_C_G0345_v730.md#statement) gives
\[
             \sum_v n_v\nu_v(1-y)\le\omega(h(y)).                    \tag{20}
\]
Indeed the \(t=1\) cyclotomic factor there has coefficient one and all remaining terms are nonnegative.
Apply (20) to \(\alpha,-\alpha\).
Since \(Q(1)=T(2)\) and \(Q(-1)=(-1)^gT(-2)\), both nonzero, we get
\[
 0\le S(T)-S_*\le
      \frac{\log|Q(1)Q(-1)|+\log N}{g}
                  \le4\omega(h_0)+\frac{\log N}{g}.                 \tag{21}
\]
Here the log product of distinct primes dividing an integer is at most the log of its absolute value.
The last term in (21) tends to zero under (4).
In fact [C933 v233, (1)](Yin_C_G0933_v233.md#statement) for these monic irreducible units gives
\[
       c\mu^{-1/3}\log(1/\mu)\le
        \log d-d^{-1}\log|\operatorname{disc}Q|\le\log d
\]
for an absolute \(c>0\) eventually.
Hence \(\mu^{-1}\ll(\log d)^3\), and (4) gives \(N\le d/\mu\) eventually.
We use the minimum over the actual exponents in \(S_*\) so that (19) is valid even when \(R_2/R_1\) grows without bound.

For instance if \(|\operatorname{disc}T|\) is squarefree, the [comparison in C995 v3](Yin_C_G0995_v3.md#scope) gives \(S(T)\ge2+\log(\pi/4)-o(1)>4/3\) eventually.
The order discriminant equals the field discriminant times the square of the index.
Only the prime two can be omitted from the squarefree product in \(S(T)\).
The [Minkowski bound in C345 v970](Yin_C_G0345_v970.md#selection) applies to the trace field of degree \(g\to\infty\).
Thus (21) suffices for both numerical thresholds in this case under (4).

<a id="flags"></a>
## Simultaneous approximation to one flag at each place

From now on use (4) and write \(\varepsilon=\omega(2Nh_0)=o(1)\).
The weights may have support varying with the record.
For \(\lambda=1\) or \(1/2\) put \(\theta_\lambda=\lambda/(1+\lambda)\).
We claim that
\[
       \max_n a_n\le \theta_\lambda A
       \quad\Longrightarrow\quad
       \sum_v n_v(E_{\lambda,v})_+
              \le \frac{2b_\lambda}{\theta_\lambda}\varepsilon R_1. \tag{22}
\]
In particular \(\lambda=1\) is available for two or more intervals of order one, including just two equal orders.
Both choices are available under (7).

Fix a place and abbreviate \(c_{n,v}(F_v)\) by \(c_n\).
Changing variables \(z=nt\) for \(t\in I\) in each integral gives
\[
 E_{\lambda,v}= b_\lambda\int_I\int_0^{w_v}
                 (k(t,r)-\theta_\lambda A)\,dr\,\frac{dt}{t},
 \qquad
 k(t,r)=\sum_{n:\ c_n/(nt)>r}a_n.
\]
For a selected set of total order \(k>\theta_\lambda A\), its sum of \(a_i a_j\) over ordered distinct selected indices is
\(k^2-\sum_{\rm selected}a_i^2\ge k(k-\theta_\lambda A)\).
It follows that \((k-\theta_\lambda A)_+\) is bounded by the ordered pair sum divided by \(\theta_\lambda A\), including the case \(k\le\theta_\lambda A\).
Integrating this bound and extending the upper limit in \(r\) to infinity gives
\[
 (E_{\lambda,v})_+
 \le\frac{b_\lambda R(I)}{\theta_\lambda A}
             \sum_{i\ne j}a_i a_j\min(c_i/i,c_j/j).
\]
In the common unimodular basis the determinant of two marked rows has valuation at least \(\min(c_i,c_j)\).
Thus
\[
 \min(c_i/i,c_j/j)\le
              \frac{\nu_v(x_i-x_j)}{\min(i,j)} .
\]
The ratio \(x_i/x_j\) is a signed nonzero power of \(\alpha\) of absolute exponent at most \(2N\).
It is a nontorsion unit of height at most \(2Nh_0\).
By (20) and the unit property of \(x_j\), the sum of \(n_v\nu_v(x_i-x_j)\) over all finite places is at most \(\varepsilon\), independently of the flag choices.
Finally \(\sum_{i\ne j}a_i a_j/\min(i,j)\le 2A\sum_i a_i/i\).
This proves (22).

<a id="metric"></a>
## The height for a common real metric

Write \(G=LL^t=\left(\begin{smallmatrix}a'&c'\\c'&b'\end{smallmatrix}\right)\), with eigenvalues \(e^{2t},e^{-2t}\), \(t\ge0\).
We need a bound uniform over metrics which can depend on the input.
For \(0\le t\le3\), uniformly for all marks,
\[
 h_L(P_n)=\frac12\log\frac{a'+b'+\sqrt{(a'-b')^2+4}}2+o(1)
                  \ \ge\ b+\log\cosh t-o(1).                         \tag{23}
\]
To see this, replace each conjugate of \(x_n\) by its phase.
On \(|\log|z||\le1\) the function \(\log\|(1,z)L\|_2\) is uniformly Lipschitz in the logarithmic radius by the singular value bounds.
Outside that range its change on taking the phase is \(O(1+|\log|z||)=O(|\log|z||)\) by the same bounds.
The mean of the absolute logarithmic radii is \(2nh_0\) and the finite terms vanish.
Apply [C904 v116, (2)](Yin_C_G0904_v116.md#powers) to the second coordinate with \(W=N\), since \((N+2)h_0\to0\).
A sign or inversion preserves Haar measure there.
The continuous circle tests for these metrics form a compact family in the uniform norm by continuity on the compact set of matrices and phases.
A finite uniform approximation therefore suffices for the error in (23).

On the circle the squared norm equals \(a'+b'+2c'\cos\phi\).
It factors as \(K|1+(c'/K)e^{i\phi}|^2\), with \(K=(a'+b'+\sqrt{(a'-b')^2+4})/2>|c'|\) by \(a'b'-(c')^2=1\).
The [centered formula of Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives log mean \(\log K\) for the squared norm.
Since \(a'+b'=2\cosh(2t)\), we have \(K\ge 2\cosh^2 t\).

For larger \(t\) hold the two eigendirections fixed.
The log norm of each transformed row is of the form \(\tfrac12\log(A'e^{2t}+B'e^{-2t})\) for nonnegative \(A',B'\) with positive sum.
This is convex by two differentiations.
At zero each marked height is at most \(b+Nh_0\), whereas at \(3\) it is at least \(b+\log\cosh 3-o(1)\).
The positive secant slope bounds the function from below beyond \(3\) by its value at \(3\).
Thus \(H\ge b-o(1)\) over all metrics, as used in (6).

If a primitive flag \(F\) has height \(-s<0\), then \(t\ge s+\log\|F\|_2\) by the smallest singular value.
For \(0<s\le1\) we obtain the uniform estimates
\[
 \begin{aligned}
 \|F\|_2\ge\sqrt5&\quad\Longrightarrow\quad H\ge b+s-o(1),\\
 \|F\|_2\in\{1,\sqrt2\}&\quad\Longrightarrow\quad
 H\ge s+\tfrac12\log(1+e^{-4s})-o(1).
 \end{aligned}                                                       \tag{24}
\]
For \(t>3\) the preceding bound at \(3\) suffices.
For \(t\le3\) the first follows from \(\log\cosh t\ge t-\log 2\).
A coordinate flag fixes one diagonal entry of \(G\) at \(e^{-2s}\).
For fixed \(a'>0\), \(K\) is increasing in \(b'\) by its formula, and \(b'\ge1/a'\).
Hence \(K\ge e^{-2s}+e^{2s}\) when either diagonal entry is fixed at \(e^{-2s}\).
For length \(\sqrt2\), (23) gives \(H\ge b+\log\cosh(s+b)-o(1)=s+\log(1+e^{-2s}/2)-o(1)\).
Squaring \(1+e^{-2s}/2\) gives at least \(1+e^{-4s}\).
This proves (24), and the listed lengths exhaust primitive integral rows since two nonzero integer coordinates of unequal absolute value have squared length at least five.

<a id="stability"></a>
## Paying for a flag of negative height

For any primitive rational row \(F\) define
\[
 \Delta_F=R_1^{-1}\sum_n a_n R_n'\sum_v n_v c_{n,v}(F).
\]
The product formula applied to each nonzero determinant gives
\[
                         0\le \Delta_F\le H+h_L(F).                 \tag{25}
\]
Indeed the determinant of the two rows is unchanged on multiplying by \(L\) and its absolute value is bounded by the product of their Euclidean norms at every complex embedding, as in [Ope26w (3.5), p. 17](../literature/pdf/Ope26w.pdf#page=17).
For \(\|F\|_2=1\) every finite determinant is a unit.
For \(\|F\|_2=\sqrt2\) it is up to sign \(1\pm x_n\), so (20) gives \(\Delta_F\le\varepsilon\) in both cases.

Two distinct rational lines have absolute determinant at least one on primitive rows.
Thus if a flag of positive weight has height \(-s<0\), its line \(F\) is unique among such negative lines and every other flag has height at least \(s\).
Write \(W_1=\sum_{v:[F_v]=[F]}n_v w_v\), \(W_2=\sum_{v:[F_v]\ne[F]}n_v w_v\).
Stability gives \(W_1-W_2\le R_1\).
At places on \(F\) use the second column, and elsewhere use \(m\le zw_v/2\).
As in [Ope26w (3.7), p. 17](../literature/pdf/Ope26w.pdf#page=17), this gives
\[
       U_1\le R_1\Delta_F+(s-Y)(W_1-W_2).
\]
When \(s\ge Y\), (25) shows that \(U_1\le R_1(H-Y)\).
Apply (19) with \(\lambda=1\) and the last bound after (14) to obtain \(\mathcal D\ge D_+(a)>0\).
This includes the boundary \(s=Y\) and needs neither (22) nor (4).

Suppose now that (22) is available for the chosen \(\lambda\).
If all flag heights with positive weights are nonnegative then \(U_\lambda/R_1\le 2b_\lambda\varepsilon/\theta_\lambda\).
For \(0<s<Y\) we have
\[
 \frac{U_\lambda}{R_1}\le
 \frac{2b_\lambda}{\theta_\lambda}\varepsilon+
             \min\{s,\ b_\lambda\Delta_F+(s-\lambda Y)_+\}.          \tag{26}
\]
The first alternative uses (22) at all places and \(s(W_1-W_2)\le sR_1\).
For the second use (22) only off \(F\).
On \(F\) bound the minimum in \(E_{\lambda,v}\) by \(c_{n,v}(F)\).
The remaining weight term is at most \((s-\lambda Y)W_1-sW_2\).
It is nonpositive when \(s\le\lambda Y\) and otherwise at most \((s-\lambda Y)R_1\) by stability.

For the first-layer assertion take \(\lambda=1\).
In the absence of a negative flag, (23) and (22) give \(H-U_1/R_1\ge b-o(1)\).
For \(s>1\) with \(s<Y\), the second alternative in (26) and (25) give \(H-U_1/R_1\ge s-o(1)\).
For \(0<s\le1\) and \(\|F\|_2\ge\sqrt5\), use the first alternative in (26) and (24).
For the smaller flags use \(\Delta_F\le\varepsilon\) in the second alternative and \(H\ge b-o(1)\).
In every case \(H-U_1/R_1\ge b-o(1)\).
Now (19) and (14) with \(X=0\) give (5).

<a id="orders"></a>
## Optimizing the flags at higher orders under (7)

For the two values \(\lambda=1,1/2\), (14) and (19) give
\[
 \frac{\mathcal D-D_+(a)/2+2C_{\rm mis}}{R_1}
     \ge H-M+\frac{1-\lambda}{2} S_* X-\frac{U_\lambda}{R_1}.       \tag{27}
\]
The count condition in (7) permits (22) for both values.
At \(\lambda=1/2\) the term with \(X\) is at least \(X/3\), while \(M\le(1+X)/3\).
Thus the lower bound is at least \(b-1/3-o(1)\) when there is no flag of negative height with positive weight.
For \(s\ge Y\) we already proved the separate bound.
For \(1<s<Y\) use \(b_{1/2}=3/4\) and (25) in (26).
Then
\[
 H-U_{1/2}/R_1\ge H-\tfrac34(H-s)-(s-Y/2)_+-o(1)
                     \ge s/2-o(1)
\]
because \(H\ge s\) and \(Y>s\).
For \(0<s\le1,\ s<Y,\ \|F\|_2\ge\sqrt5\) use the first alternative of (26) with (24), giving \(H-U_{1/2}/R_1\ge b-o(1)\).

It remains to consider \(\|F\|_2\in\{1,\sqrt2\}\) and \(0<s\le1,\ s<Y\).
Here \(\Delta_F\le\varepsilon\), so (27) gives both
\[
             H-M-o(1),\qquad H-M-(s-Y/2)_++X/3-o(1)
\]
as lower bounds for the same left side.
If \(s\le Y/2\) the second suffices.
If \(Y/2<s<Y\), take one third of the first and two thirds of the second.
Since \(M\le Y/3+2(1+X)/9\) by its definition, the result is at least
\[
     H-\tfrac23s-\tfrac29-o(1)
       \ge \tfrac13s+\tfrac12\log(1+e^{-4s})-\tfrac29-o(1).
\]
The derivative of the last function of \(s\) before the error is \(1/3-2/(e^{4s}+1)\).
Its minimum over \(s\ge0\) is \(c_0\) at \(s=(\log5)/4\).
This proves (8).
For the numerical comparisons \(0.00305<c_0<0.00306<b-1/3\) and \(b-1/3>0.01324\), one may sum
\(2\sum_{j=0}^{16} r^{2j+1}/(2j+1)\) for \(\log x\), \(r=(x-1)/(x+1)\), at \(x=2,5,6/5\).
Integrating the geometric series gives a residual between zero and \(2r^{35}/(35(1-r^2))\).

<a id="limits"></a>
## Comparison with the earlier calculations and remaining restrictions

For the [L467 intervals](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) let \(N\ge2\) and take \(I=[1-e,1+e)\), \(0<e<1/(8N^2)\), all indices through \(N\), \(a_n=1\) and \(x_n=\alpha^n\).
These intervals are aligned since \(2e/(1-e)\le1/N\).
At zero weights the exact gain is
\[
       \tfrac12 C^0(a)=\frac{e}{1-e^2}
                      \sum_{n\le N}\frac{\log n}{n}
                    =\tfrac12 e(\log N)^2+O(e).
\]
Indeed the prime powers dividing \(n\) supply a sum of \(\log n\), and comparison with the integral of \((\log x)/x\) gives the estimate since this function is eventually decreasing.
The diagonal term in \(C_P\) is
\[
       \frac{e}{1-e^2}
       \left(H_0\left(\frac{1+e}{1-e}\right)-\Gamma_0\right)
                    \sum_{n\le N}\frac1n
       \ \ge\ 2e(\log N)^2-O(e\log N).
\]
Here \(H_0(1+t)=1-\log t+O(t)\) at zero and the harmonic sum is \(\log N+O(1)\).
Thus the leading factor four in the raw diagonal estimate of L467 gives a factor two after the \(1/2\) in (1), with these leading factors attained for \(e\) a fixed positive multiple of \(N^{-2}\) in that range.
The signed comparison permits arbitrary aligned sets and reaches (13) for the full disjoint range on consecutive indices.
The comparison of the archimedean forms uses the rational hypothesis even when all weights for the original marks are zero.

The [comparison window of C147 v244](Yin_C_G0147_v244.md#window) concerns (10.14) of Ope26w with a coefficient field, proportional orders across embeddings, a support ratio at most three and prescribed local factorizations of a constructed Salem family.
Its [bound (12)](Yin_C_G0147_v244.md#kernels) controls a constant-mark difference form on that window.
Here the distinct marks determine the signs between intervals, the flags are rational, and (2) permits unbounded overall frequency ratio under control of \(C_{\rm mis}\).
The comparison is for Theorem 2.1 and leaves the other tests in [the scope discussion of C147 v244](Yin_C_G0147_v244.md#scope) separate.

The powers alone attain the scalar ceiling at order one in the compatible case.
The extra layer in (16) needs a deeper unramified congruence for positive gain and can lose the entire local derivative charge.
The [discriminant deficit](Yin_C_G0933_v233.md#statement) bounds the normalized log discriminant of \(Q\) from above and yields the exponent estimate in (21).
It supplies no lower bound here for the part of the trace discriminant supported at primes of valuation exactly one.
In particular the hypotheses on \(S_*\) have not been established for arbitrary shrinking records.
The estimates also leave open large unmatched overlaps, unrestricted concentration of the orders for optimized flags and the choice of more general algebraic marks.
They give no resolution of the [unrestricted alternatives](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision conditional-interval-comparison

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:38 |
| status | proved |
| reason | I accept the stated conditional inequalities and the local calculations after R3346 and R3347. The two rational instances of the global comparison are explicit hypotheses. This decision does not verify the proof of that comparison in Parts II through IV of Ope26w. The signed test with mean zero on each interval preserves contact on aligned slots and pays a controlled internal cost. At order one this leaves a positive difference for the stated aligned power tests, including the indicated stable flag and metric choices. The local identity (16) needs no global inequality. The higher order comparisons retain the stated conditions on the trace discriminant and on the distribution of orders. The known discriminant deficit alone does not establish those conditions. No contradiction with the full comparison follows in the covered regimes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1031 v1](#statement) | Signed frequency comparison under two rational hypotheses, obstruction for aligned power intervals, a local identity for two slots and conditional higher order estimates. |
| argument | [Rational hypothesis](#input) | Definitions and the precise unverified global input. |
| argument | [Coordinate tests](#signs) | Two scalar comparisons. |
| argument | [Single interval](#interval) | Mean zero profile and internal cost. |
| argument | [Different intervals](#pairs) | Interaction bound and loss at unmatched frequencies. |
| argument | [Power marks](#marks) | Conjugations and signs. |
| argument | [Isolated slots](#pivots) | Column upper bound and equality on compatible chains. |
| argument | [Two layers at one slot](#slots) | Exact local comparison on a pair of slots. |
| argument | [Simple primes](#simple) | Contribution retained from the trace discriminant. |
| argument | [Quadratic ramification](#quadratic) | Cost with and without a flag shift. |
| argument | [Height comparison](#sum) | Combining isolated losses. |
| argument | [Rational flags](#flags) | Simultaneous weight thresholds. |
| argument | [Archimedean metric](#metric) | Height uniformity. |
| argument | [Stable data](#stability) | Effect of a negative flag height. |
| argument | [Optimization](#orders) | Orders, balances and numerical constants. |
| argument | [Scope](#limits) | Unmatched overlaps and missing arithmetic input. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant deficit. |
| dependency | [../audits/literature/Ope26w/readme.md](../audits/literature/Ope26w/readme.md#edition) | Fixed OpenAI manuscript of 14 December 2026. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | Local definitions and global comparison at the indicated conditional scope. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#audit-scope) | Uninspected parts of the global proof. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#statement) | Trace polynomial and inverse pairing. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant bound. |
| dependency | [C147 v244](Yin_C_G0147_v244.md#kernels) | Integral forms on intervals. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#first-order-ring) | First order local lifts. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#comparison) | Local differential comparison. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#simple) | Simple prime definition and local conditions. |
| dependency | [Con26e](../audits/literature/Con26e/Yin_U001.md#con26e-u001) | Local factorization input. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#local) | Ramified roots. |
| dependency | [C147 v244](Yin_C_G0147_v244.md#quadratic) | Quadratic loss. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#statement) | Uniform proximity estimates. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#scope) | Discriminant scope. |
| dependency | [C345 v970](Yin_C_G0345_v970.md#selection) | Uniformity for the relevant powers. |
| dependency | [C904 v116](Yin_C_G0904_v116.md#powers) | Angular comparison of powers. |
| dependency | [C147 v244](Yin_C_G0147_v244.md#window) | Comparison on one window. |
| dependency | [C147 v244](Yin_C_G0147_v244.md#scope) | Earlier comparison limits. |
| support | [../ledger/Yin_L_G0467_v1.md](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | Earlier computation on a narrow sequence of intervals. |
| review | [R3346](../audits/reviews/Yin_R_G3346_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3347](../audits/reviews/Yin_R_G3347_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-conditional-interval-comparison)
