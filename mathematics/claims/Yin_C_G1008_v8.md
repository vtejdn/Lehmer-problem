---
author: Yin
---

# Ternary bases of weighted moment kernels and multiplicities in paired determinants

<a id="origin"></a>
## Can the two weighted kernels be realized separately?

On 31 December 2026 UTC I developed this construction as a delegated proof writer for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [question in S73](../strategies/Yin_S_G0073.md#orders) comes from the [interior interval in C1008 v4](Yin_C_G1008_v4.md#limits).
For \(L\) consecutive exponents consider the direct realization with exactly one ternary outer product at each exponent.
The [complementary spaces in C1008 v4](Yin_C_G1008_v4.md#dual) lead to two systems of weighted moment equations.
Evaluation at \(-1\) limits the number of moments when the weights are small integers.
Here random integral weights at the necessary exponential scale give a full ternary basis on each side.
The multiplicity question also involves the products of the two weights at each node.

<a id="statement"></a>
## The height of the weights and the order of the determinant

Take integers \(1\le s<L\), put \(r=L-s\) and \(E=\{0,\ldots,L-1\}\), and use natural logarithms.
Write \(v_j(t)=(1,t,\ldots,t^{j-1})^{\mathsf T}\), with first entry one also at zero.
For \(x\in(\mathbb Q^\times)^L\) let \(A(x)\) have columns \(x_e v_s(e)\) for \(e\in E\).
A ternary basis for \(\ker A(x)\) is an \(r\)-by-\(L\) matrix \(X\) with entries in \(\{-1,0,1\}\), rank \(r\) and \(XA(x)^{\mathsf T}=0\).
We use the real kernel, and the same rows give a basis over \(\mathbb Q\) for the rational solutions.

**One kernel.**
If such a basis exists and the \(x_e\) are integers, then
\[
                        2^s\le\sum_{e\in E}|x_e|.                      \tag{1}
\]
For the random construction take
\[
              s=\lceil(\log L)^2\rceil,\qquad H=2^s
\]
and choose the \(x_e\) independently and uniformly from \(\{H,\ldots,2H-1\}\).
As \(L\to\infty\), the probability of a ternary basis tends to one.
Call an integral vector primitive when its coordinates have greatest common divisor one.
For this choice of \(s\), the least possible maximum absolute coordinate of a primitive integral weight vector admitting a ternary basis lies between \(2^s/L\) and \(2^{s+1}\) for all sufficiently large \(L\).
Its \(s\)-th root tends to two.

**Pairing the bases.**
For general \(1\le s<L\), let \(X,Y\) be ternary bases for \(x,y\), respectively.
Put
\[
 P(t)=\prod_{e\in E}(t-e),\qquad D(z)=\operatorname{diag}(z^e)_{e\in E},
 \qquad M(z)=XD(z)Y^{\mathsf T}.
\]
Use the [Hankel matrices of C1008 v4](Yin_C_G1008_v4.md#statement),
\[
 \theta=z\,d/dz,\qquad B_j(h)=(\theta^{u+v}h)_{0\le u,v<j},
 \qquad H_j(h)=\det B_j(h)\quad(1\le j\le L).
\]
For
\[
       f(z)=\sum_{e\in E}\frac{z^e}{x_e y_e P'(e)^2},
       \qquad g(z)=\sum_{e\in E}x_e y_e z^e
\]
there are \(T_x,T_y\in\operatorname{GL}_r(\mathbb Q)\) and \(C\in\mathbb Q^\times\) such that
\[
 M(z)=T_x B_r(f)T_y^{\mathsf T},\qquad
 \det M(z)=C z^{L(L-1)/2}H_s(g)(z^{-1})\ne0.                         \tag{2}
\]
Conversely, a direct representation \(XD(z)Y^{\mathsf T}=T B_r(h)S\) with ternary \(r\)-by-\(L\) matrices \(X,Y\), constant invertible complex \(T,S\) and rational \(h\) of support \(E\) gives such rational weights with \(f\) proportional to \(h\).
The realization in (2) costs \(N=L\) in (5) of C1008 v4 and gives a signed monomial determinant of size \(n=2(L+r)\) equal to a nonzero integer multiple of \(\det M\).

Let \(B\) be the largest absolute coefficient of the primitive integer polynomial proportional to \(g\).
A nonzero complex number is nontorsion if it has infinite multiplicative order.
Let \(\alpha\) be a nontorsion zero of \(\det M\) of multiplicity \(k>0\).
Put \(d=[\mathbb Q(\alpha):\mathbb Q]\).
Then
\[
 kd\le s(L-s),\qquad
 k\le 2\big(s^2\log L+s\log B\big)\big(\log(3d)\big)^3.              \tag{3}
\]

**The two weight intervals.**
Return to \(s=\lceil(\log L)^2\rceil\).
Two independent draws in the construction above admit both bases with probability tending to one.
Every realized pair in those intervals has \(k=O((\log L)^8)\) at every nontorsion zero.
For arbitrary rational weights at this \(s\), any sequence of pairs with \(L\to\infty\) and \(k/(L\log L)\to\infty\) must satisfy
\[
             \frac{s\big(\log(3s)\big)^3\log B}{L\log L}
                       \longrightarrow\infty.                        \tag{4}
\]

Fix \(C_0\ge1\).
Choose two intervals of \(W_x,W_y\) consecutive nonzero integers, respectively, with absolute values bounded by \(C_0W_x,C_0W_y\) on the respective intervals.
The positive integer widths may vary with \(L\).
Draw all coordinates independently, each uniformly in its corresponding interval.
For all sufficiently large \(L\) depending only on \(C_0\), the probability that there exist both bases and a nontorsion zero of their determinant of order at least \(L\log L\) is at most \(2^{-L}\).

<a id="parity"></a>
## Evaluation at minus one

For any \(j\) distinct ordered nodes \(t_1<\cdots<t_j\), the determinant with columns \(v_j(t_i)\) is \(\prod_{i<\ell}(t_\ell-t_i)\).
This is the formula for the transpose of the matrix in [Kra99, arXiv v3, §2.1, p. 5, (2.1)](../literature/pdf/Kra99--arxiv-v3.pdf#page=5), where I checked the formula and the proof by divisibility and coefficient comparison.
Thus \(A(x)\) has rank \(s\).
If \(X\) is a ternary basis, its kernel consists exactly of the vectors \((x_e p(e))_{e\in E}\) with \(\deg p<s\), by inclusion and dimension.

For integral \(x\), every row \(u\) of \(X\) gives \(F_u(z)=\sum_e u_e x_e z^e\in\mathbb Z[z]\).
The first \(s\) derivatives starting with order zero vanish at one since the falling factorial of order \(j\) is a polynomial of degree \(j\) in \(e\).
Division by the monic polynomial \((z-1)^s\) therefore gives an integer polynomial, so \(2^s\) divides \(F_u(-1)\).
If the sum in (1) were smaller, every \(F_u(-1)\) would vanish.
This would put \((x_e(-1)^e)_e\) in \(\ker X\).
Since all \(x_e\ne0\), a polynomial of degree below \(s\) would agree with \((-1)^e\) at \(0,\ldots,s\).
Taking the \(s\)-th forward difference gives zero on the polynomial and \((-2)^s\) on the signs, a contradiction.

<a id="integral"></a>
## A second moment for the span of the ternary solutions

For the random construction fix \(x\) temporarily and write \(A=A(x)\).
Take independent \(\xi_e\) with probabilities \(1/4,1/2,1/4\) at \(-1,0,1\), independently of \(x\).
Every ternary vector has positive probability.
Consequently the ternary solutions span \(\ker A\) exactly when
\[
       \mathbb E_\xi\big[(v\cdot\xi)^2\mathbf 1_{\{A\xi=0\}}\big]>0    \tag{5}
\]
for every real unit vector \(v\in\ker A\).
Indeed the expectation vanishes precisely when \(v\) is perpendicular to all those solutions, and a proper subspace of the kernel has a nonzero orthogonal complement within it.

Integrate \(t=(t_0,\ldots,t_{s-1})\) over \([-1/2,1/2)^s\) with Lebesgue measure of total mass one.
Set
\[
 p_t(w)=\sum_{j=0}^{s-1}t_j w^j,\qquad
 \Psi_v(t)=\mathbb E_\xi\left[(v\cdot\xi)^2
            \exp\left(2\pi i\sum_e \xi_e x_e p_t(e)\right)\right].
\]
The integral of \(\exp(2\pi i a t_j)\) over one coordinate is one for \(a=0\) and zero for any nonzero integer \(a\), by direct integration.
The coefficients of \(t_j\) in \(\sum_e \xi_e x_e p_t(e)\) are the integer entries of \(A\xi\).
Integrating the finite expectation term by term therefore gives the left side of (5) as \(\int \Psi_v(t)\,dt\), and symmetry under \(\xi\mapsto-\xi\) makes \(\Psi_v\) real.

For any reals \(u_e\) congruent to \(x_ep_t(e)\) modulo one, write
\[
 \phi(u)=\mathbb E_\xi\exp(2\pi i\xi_e u)
        =\tfrac12+\tfrac12\cos(2\pi u)=\cos^2(\pi u).
\]
Independence gives the product \(\prod_e\phi(u_e+\lambda v_e)\) for the expectation of the exponential with these shifted arguments.
Its second derivative at \(\lambda=0\) is \(-4\pi^2 \Psi_v(t)\) by differentiating each term of the finite sum.
Where all factors are positive the first two logarithmic derivatives of \(\phi\) are \(-2\pi\tan(\pi u)\) and \(-2\pi^2\sec^2(\pi u)\).
Hence
\[
 \Psi_v(t)=\prod_e\phi(u_e)
 \left(\tfrac12\sum_e v_e^2\sec^2(\pi u_e)
        -\left(\sum_e v_e\tan(\pi u_e)\right)^2\right).               \tag{6}
\]

<a id="lifting"></a>
## Approximating a phase by an integer-valued polynomial

Put
\[
             \eta=L^{-1/5},\qquad b=\left\lfloor\frac{\sqrt L}{4s}\right\rfloor.
\]
Write \(\|w\|\) for the distance of a real number to the nearest integer.
For fixed \(t\), call \(e\) exceptional if \(\|p_t(e)\|>\eta/H\).
Let \(\mathcal G\) be the set of \(t\) with fewer than \(b\) exceptional indices.
This set is independent of \(x\).
We show that for every \(t\in\mathcal G\) there is a polynomial \(I\) of degree below \(s\), integer-valued on \(\mathbb Z\), such that
\[
                 \max_{e\in E}|p_t(e)-I(e)|\le 2s\eta/H.             \tag{7}
\]

The exceptional positions split the other indices into at most \(b+1\) intervals, one of length at least \((L-b)/(b+1)\).
This lower bound is asymptotic to \(4s\sqrt L\).
Interpolate \(I\) at the first \(s\) positions in that interval using the nearest integers to \(p_t\).
For a polynomial \(q\) of degree below \(s\) and any integer step \(h\) we have
\[
                q(e)=\sum_{j=1}^s(-1)^{j-1}\binom{s}{j}q(e+jh).     \tag{8}
\]
Indeed subtracting a translate lowers the degree, and \(s\) iterations give the identity by expansion.
Applying (8) to \(I\) with steps \(1\) and \(-1\) propagates integrality to all integers.

Take \(q=p_t-I\).
Whenever the \(s\) values on the right of (8) have absolute value at most \(\eta/H\), the left side has absolute value at most \((2^s-1)\eta/H<1/2\) for large \(L\).
Thus if \(e\) is nonexceptional, \(I(e)\) is the nearest integer to \(p_t(e)\) and \(|q(e)|\le\eta/H\).
Stepping through the initial interval proves this estimate throughout it.

Extend the interval one index at a time until it covers \(E\), keeping the estimate at its nonexceptional positions.
At each new endpoint \(e\), if the previous length is \(\ell\), use the direction into the old interval and \(1\le |h|\le\lfloor\ell/s\rfloor\).
Each exceptional position rules out at most \(s\) choices since each \(j\) in (8) fixes at most one step reaching that position.
There are at most \(sb\le\sqrt L/4\) forbidden choices, while \(\lfloor\ell/s\rfloor\ge\sqrt L\) for large \(L\).
Using an available step gives the required estimate at every new nonexceptional endpoint.

For an arbitrary \(e\) choose a direction in \(E\) with at least \((L-1)/2\) positions beyond \(e\).
Choose \(h\) in that direction with \(1\le |h|\le\lfloor(L-1)/(2s^2)\rfloor\) such that every \(e+h j^2\), \(1\le j\le s\), is nonexceptional.
Again at most \(sb\) steps are forbidden and now \(L/(2s^2)\) grows faster than \(\sqrt L\).
Interpolate \(q(e+h w)\) at \(w=1^2,\ldots,s^2\) and evaluate at zero.
The polynomial taking value one at \(j^2\) and zero at all the other nodes is \(\prod_{\ell\ne j}(w-\ell^2)/(j^2-\ell^2)\), with \(1\le\ell\le s\).
The resulting interpolation is exact because a difference of degree below \(s\) vanishes at all \(s\) nodes.
Factoring the differences of squares gives the absolute coefficient at zero
\[
 \prod_{\ell\ne j}\frac{\ell^2}{|j^2-\ell^2|}
       =\frac{2(s!)^2}{(s-j)!(s+j)!}
       =2\prod_{a=0}^{j-1}\frac{s-a}{s+a+1}\le2.
\]
Summing the \(s\) contributions proves (7).

<a id="positive"></a>
## A uniform positive contribution

For \(t\in\mathcal G\) take \(u_e=x_e(p_t(e)-I(e))\).
Integrality gives the congruence required in (6), and (7) gives \(\max_e|u_e|\le4s\eta\).
Since \(p_t-I\) has degree below \(s\), the vector \(u\) is in the row space of \(A\).
In particular \(v\cdot u=0\) for every \(v\) in (5).

For \(|w|\le1/2\), the inequalities \(|\sin w|\le|w|\) and \(\cos w\ge1-w^2/2\) give \(|\tan w|\le2|w|\).
Integration of \(\tan^2 w\) from zero to \(w\) then bounds \(|\tan w-w|\) by \(4|w|^3/3\).
For large \(L\) we have \(4\pi s\eta\le1/2\).
Using \(\sum_e|v_e|\le\sqrt L\) and the orthogonality above gives
\[
 \left|\sum_e v_e\tan(\pi u_e)\right|
     \le \tfrac43\sqrt L(4\pi s\eta)^3=o(1)
\]
since \(\sqrt L\,\eta^3=L^{-1/10}\).
The first term in parentheses in (6) is at least \(1/2\), so \(\Psi_v(t)\ge\frac14\prod_e\phi(u_e)\) on \(\mathcal G\) for large \(L\).

The box \(|t_j|\le 1/(HL^{s+2})\) has volume \(V=(2/(HL^{s+2}))^s\).
There \(|p_t(e)|\le s/(HL^3)\), so the box lies in \(\mathcal G\).
By periodicity and \(1-\phi(w)=\sin^2(\pi w)\),
\[
 \prod_e\phi(u_e)=\prod_e\phi(x_ep_t(e))
       \ge 1-\sum_e\sin^2(\pi x_ep_t(e))
       \ge 1-4\pi^2s^2 L^{-5}\ge\tfrac12
\]
for large \(L\), where the product inequality follows by induction for factors in \([0,1]\).
Consequently \(\int_{\mathcal G}\Psi_v(t)\,dt\ge V/8\) for all these \(v\) and every allowed \(x\).

<a id="tail"></a>
## Averaging the remaining integral over the weights

For \(a\) uniform on \(\{H,\ldots,2H-1\}\) and \(d_0=\|w\|\), we have
\[
 \mathbb E_a\phi(aw)\le 1-\tfrac1{64}\min(1,H^2d_0^2).               \tag{9}
\]
To see this put \(D_0=\mathbb E_a\exp(2\pi i a w)\).
If \(d_0\ge1/H\), summing the geometric progression gives
\[
         |D_0|\le\frac{1}{H|\sin(\pi w)|}\le\frac{1}{2Hd_0}\le\tfrac12,
\]
using concavity of sine on \([0,\pi/2]\).
For \(d_0\le1/H\), take an independent copy \(a'\).
The event \(H/4\le a-a'\le H/2\) has probability at least \(1/8\), since \(4\mid H\) for large \(L\) and at least \(H/4\) differences each occur in at least \(H/2\) ordered pairs.
On this event \(|\sin(\pi(a-a')w)|\ge Hd_0/2\) by the same sine bound.
Expanding the square of the mean gives
\[
           1-|D_0|^2=2\mathbb E_{a,a'}\sin^2(\pi(a-a')w)
                     \ge H^2d_0^2/16.
\]
Both cases give (9) since \(1-\mathbb E_a\phi(aw)=(1-\operatorname{Re}D_0)/2\ge(1-|D_0|^2)/4\).

For every unit vector \(v\), expand \((v\cdot\xi)^2\) in the defining expectation for \(\Psi_v\).
In the term indexed by \(i,j\), bound \(|v_i v_j|\) and the absolute expectation on the coordinates in \(\{i,j\}\) by one.
Independence gives the other factors exactly, including when \(i=j\).
Thus a bound independent of \(v\) is
\[
         |\Psi_v(t)|\le U_x(t)=
              \sum_{i,j\in E}\prod_{e\in E\setminus\{i,j\}}\phi(x_ep_t(e)).
\]
For \(t\notin\mathcal G\), at least \(b-2\) exceptional positions remain in each product.
The independent weights, (9) and \(1-u\le\exp(-u)\) give
\[
 \mathbb E_x\int_{\mathcal G^c}U_x(t)\,dt
       \le L^2\exp\big(-(b-2)\eta^2/64\big).
\]
Here the expectation is a finite sum and the integration domain has volume at most one.
On the event that the integral is at least \(V/16\), it contributes at least \(V/16\) times the probability of that event to its expectation.
The probability is therefore at most
\[
             16 L^2 V^{-1}\exp\big(-(b-2)\eta^2/64\big)=o(1).        \tag{10}
\]
Indeed \(\log V^{-1}=s((s-1)\log 2+(s+2)\log L)=O((\log L)^5)\), while \((b-2)\eta^2\sim L^{1/10}/(4s)\).

Outside this event the integral in (5) is at least \(V/8-V/16>0\) simultaneously for every unit vector in the kernel of the sampled matrix.
Selecting \(r\) independent solutions gives the desired basis.
Dividing \(x\) by its common divisor preserves the kernel, so (1) and the construction give the asserted bounds on the primitive height.
Taking \(s\)-th roots uses \((\log L)/s\to0\).
The probability that at least one of two draws fails is at most twice the bound in (10), by adding the two failure probabilities.

<a id="dual"></a>
## Recovering the weights on the orthogonal complements

Return to arbitrary \(1\le s<L\).
For \(0\le j\le L-2\), interpolation at the nodes of \(E\) gives
\[
 t^j=\sum_{e\in E}e^j\frac{P(t)}{(t-e)P'(e)},\qquad
                   \sum_{e\in E}\frac{e^j}{P'(e)}=0.               \tag{11}
\]
The two sides of the first identity have degree below \(L\) and agree on \(E\).
The second identity compares the coefficients of \(t^{L-1}\).
In the [complement calculation of C1008 v4](Yin_C_G1008_v4.md#dual), take the matrix \(R_x\) with columns
\[
                         \frac{v_r(e)}{x_eP'(e)}.
\]
Every entry of \(R_x A(x)^{\mathsf T}\) vanishes by (11) since \((r-1)+(s-1)=L-2\).
The ranks of \(R_x\) and \(A(x)\) are \(r\) and \(s\) by the nonzero Vandermonde minors, so the rows of \(R_x\) span the orthogonal complement of the row space of \(A(x)\).
Both \(R_x\) and \(X\) are rational bases there, hence \(X=T_xR_x\) with \(T_x\in\operatorname{GL}_r(\mathbb Q)\).
The same argument with \(x\) replaced by \(y\) gives \(Y=T_yR_y\).
As \(\theta^j z^e=e^j z^e\), multiplying the two column factors at each node gives the first identity of (2).

For the converse, write \(h(z)=\sum_{e\in E}c_e z^e\) with every \(c_e\ne0\).
Equality of the coefficient matrices of rank one forces
\[
 X_{\cdot e}=\lambda_e T v_r(e),\qquad
 Y_{\cdot e}=\mu_e S^{\mathsf T}v_r(e),\qquad \lambda_e\mu_e=c_e
\]
for nonzero complex scalars, by comparing column and row spaces.
In particular \(X,Y\) both have rank \(r\).
The equations \(\sum_e X_{\cdot e} w_e e^j=0\) for \(0\le j<s\) have rational coefficients in the unknowns \(w_e\).
After multiplication by \(T^{-1}\) they are exactly
\[
                   \sum_e\lambda_e w_e e^a=0,\qquad 0\le a\le L-2,
\]
because the sums of the two row indices cover this entire range.
The system has rank \(L-1\), and (11) gives the solution \(w_e=1/(\lambda_e P'(e))\).
Eliminating in the original rational system gives a rational generator \(x\) of this line, with every coordinate nonzero.
Likewise \(y\) is a rational generator proportional to \((1/(\mu_e P'(e)))_e\).
These choices give the required kernels and \(1/(x_e y_e P'(e)^2)\) is a fixed nonzero multiple of \(c_e\) at every node.

<a id="pair"></a>
## Passing to the complementary determinant

For \(I\subseteq E\) write \(\sigma(I)=\sum_{i\in I}i\) and \(\mathcal V(I)=\prod_{i<j,\ i,j\in I}(j-i)\).
If \(h(z)=\sum_{e\in E}c_e z^e\), then
\[
             H_j(h)(z)=\sum_{|I|=j}\mathcal V(I)^2
                              z^{\sigma(I)}\prod_{i\in I}c_i.        \tag{12}
\]
Indeed column \(a\), indexed from zero, of \(B_j(h)\) is \(\sum_e c_e z^e e^a v_j(e)\).
Expanding in the columns kills repeated nodes.
For one set \(I\) the determinant of the ordered columns \(v_j(i)\) gives \(\mathcal V(I)\), and summing the products of the powers with the permutation signs gives its transpose determinant.
If every \(c_e\ne0\), the least and greatest sums come uniquely from the first and last \(j\) nodes, so the polynomial is nonzero even if other sums coincide.

For \(J=E\setminus I\), counting differences inside \(J\) twice and cross differences once gives
\[
             \prod_{e\in J}P'(e)^2
                 =\frac{\mathcal V(J)^2\mathcal V(E)^2}{\mathcal V(I)^2}.
\]
Insert the coefficients of \(f\) into (12) with \(j=r\), take the common denominator over \(E\) and use \(\sigma(I)=L(L-1)/2-\sigma(J)\).
The complementary terms are exactly those of \(H_s(g)(z^{-1})\) in (12), proving (2) with
\[
 C=\frac{\det(T_x)\det(T_y)\mathcal V(E)^2}
            {\prod_{e\in E}x_e y_e P'(e)^2}.
\]
In particular the change of variables preserves orders at corresponding nonzero points since inversion has nonzero derivative there.
Taking \(U=X\), \(V=Y^{\mathsf T}\) and the \(L\) distinct exponents \(e\) in [C1008 v4, (5) and (10)](Yin_C_G1008_v4.md#signs) gives the stated size and integer factor.
The nonvanishing just proved verifies the determinant hypothesis of that construction.

<a id="height"></a>
## Bounding the order through the primitive coefficients

Choose \(g_*=c g\) with \(c\in\mathbb Q^\times\) so that \(g_*\) has integer coefficients of greatest common divisor one.
By (12) we have \(H_s(g_*)=c^s H_s(g)\), so all orders are unchanged.
The sum of absolute coefficients satisfies
\[
 \|H_s(g_*)\|_1\le\binom Ls L^{s(s-1)}B^s,\qquad
              \log\|H_s(g_*)\|_1\le s^2\log L+s\log B.              \tag{13}
\]
Indeed each difference has magnitude at most \(L\) and \(\binom Ls\le L^s\).
For \(j=s\), the extreme exponents in (12) differ by \(s(L-s)\) since translating the first \(s\) nodes by \(L-s\) gives the last \(s\).

Use the [Haar probability integral of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the total logarithmic measure.
For a nonzero polynomial \(Q(z)=a\prod_i(z-\gamma_i)\) the [one-variable deduction](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(Q)=\int_0^1\log|Q(\exp(2\pi i t))|\,dt
     =\log|a|+\sum_i\log\max(1,|\gamma_i|).
\]
Here one removes the power of \(z\) at zero before applying the centered formula, and circle zeros give integrable logarithms and zero correction.
Thus \(m(Q)\le\log\|Q\|_1\) by the circle bound, and nonzero integer polynomials have nonnegative logarithmic measure.

By (2), \(\beta=\alpha^{-1}\) is a zero of \(H_s(g_*)\) of order \(k\).
It has the same degree \(d\) as \(\alpha\) since each generates the other's field.
Its primitive irreducible integer polynomial \(F\) with positive leading coefficient has nonzero constant term.
The derivative of \(F\) is nonzero and of smaller degree, so irreducibility makes every root simple.
Factoring out the maximal power of \(F\) over \(\mathbb Q\) leaves a polynomial nonzero at \(\beta\), so that power is \(F^k\).
The quotient is integral by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
Indeed writing it as a rational scalar times a primitive integer polynomial leaves a primitive product with \(F^k\), forcing the scalar's denominator in lowest terms to be one.
The same divisibility holds after removing the initial monomial from \(H_s(g_*)\) because \(F(0)\ne0\).
The degree remaining is \(s(L-s)\), giving the first inequality of (3).
Additivity of the root sum and (13) give
\[
                    k\,m(F)\le s^2\log L+s\log B.                   \tag{14}
\]

For \(d\ge2\) use [Vou96, arXiv v1, §1, p. 1 and Corollary 2, p. 4](../audits/literature/Vou96/Yin_U001.md#height).
I checked the normalization and corollary against the retained edition and use the theorem at the statement scope of that audit.
The proof of Corollary 2 was outside this check.
The number \(\beta\) is nonzero and of infinite multiplicative order, so the corollary gives \(m(F)=d\,h(\beta)>2/(\log(3d))^3\), where \(h(\beta)\) denotes the absolute logarithmic height.
For \(d=1\), a nonzero rational number of infinite order has numerator or denominator of absolute value at least two in lowest terms, giving \(m(F)\ge\log 2\).
Both cases give \(m(F)\ge 1/(2(\log(3d))^3)\), which proves (3) by (14).

<a id="boxes"></a>
## Increasing the two intervals

Let \(s=\lceil(\log L)^2\rceil\).
For the first construction \(B\le4H^2\) since taking the primitive part only decreases the absolute integer coefficients or leaves them unchanged.
Using \(d\le sL\) in (3) gives \(k=O((\log L)^8)\).

For general weights, if \(k\ge L\log L\), then \(d\le s/\log L\le s\) for large \(L\).
Consequently
\[
 \frac{k}{L\log L}\le
 \frac{2s^2(\log(3s))^3}{L}
 +\frac{2s(\log(3s))^3\log B}{L\log L}.
\]
The first term tends to zero, proving (4).

For a single interval of width \(W\) as in the statement, fix a nonzero ternary vector \(u\).
If its support has at most \(s\) elements, independence of the corresponding columns of \(A(x)\) excludes \(A(x)u=0\).
Otherwise fix all weights except at \(s\) distinct positions of the support.
The system for the remaining weights has columns \(u_e v_s(e)\) at those positions, which form an invertible matrix.
At most one of the \(W^s\) equally likely tuples works.
Summing the probabilities over fewer than \(3^L\) vectors bounds the probability of even one nonzero ternary solution by \(3^L W^{-s}\).

Set \(W=\max(W_x,W_y)\).
If \(W^s\ge6^L\), the side with width \(W\) has probability at most \(2^{-L}\) of admitting a basis, since \(r\ge1\).
If \(W^s<6^L\), then \(B\le C_0^2 W^2\), so \(s\log B\le 2s\log C_0+2L\log 6\).
For a putative \(k\ge L\log L\), (3) would give
\[
       k\le 2\big(s^2\log L+2s\log C_0+2L\log 6\big)(\log(3s))^3
           =o(L\log L).
\]
This is impossible for sufficiently large \(L\) uniformly over the widths in this second case.

<a id="limits"></a>
## What the direct realization leaves open

The size \(n=2(L+r)\) is between \(2L\) and \(4L\), so the [multiplicity test of S73](../strategies/Yin_S_G0073.md#mechanism) asks for \(k/(L\log L)\to\infty\) in this realization.
For \(\alpha\ne0\) and \(\beta=\alpha^{-1}\), if \(g\) has order \(K\ge s-1\) at \(\beta\), then [C1008 v4, (7)](Yin_C_G1008_v4.md#trigger) applied at size \(s\) and (2) give \(\operatorname{ord}_\alpha\det M=s(K-s+1)\), including order zero at equality.
The estimate (3) also covers the [interior intervals of C1008 v4, (9)](Yin_C_G1008_v4.md#interval) without imposing a zero of \(g\) at \(\beta\).
At the proposed growth rate (4) requires a much larger primitive coefficient height than the first construction permits.
The probability estimate leaves open exceptional pairs of weights with both the required ternary bases and high nontorsion order.
It concerns the stated sampling model at \(s=\lceil(\log L)^2\rceil\) and the direct representation with one outer product per consecutive exponent.
The general signed determinant question and the unrestricted Mahler measure problem remain open here.

## Assessment history

### Decision random-weights

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:18 |
| status | proved |
| reason | I adopt the statement and estimates (1) through (4) with their proof after R3043. I checked the interpolation steps for the exceptional phases, uniformity of the second moment in the kernel direction, and the complementary determinant calculation. The last probability bound concerns the joint event of two ternary bases and a high order. It does not exclude special correlated weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v8](#statement) | Typical weights at the indicated exponential height admit a full ternary basis. The paired determinant has small multiplicity in these boxes. Enlarging the independent intervals does not give a likely simultaneous example. |
| argument | [Parity](#parity) | A necessary bound for the sum of absolute weights. |
| argument | [Second moment](#integral) | Testing all real kernel directions. |
| argument | [Phase lifting](#lifting) | Extension from the good indices. |
| argument | [Positive region](#positive) | The uniform lower estimate. |
| argument | [Remaining phases](#tail) | Expected contribution and exceptional probability. |
| argument | [Complementary kernels](#dual) | Recovering the rational weights. |
| argument | [Paired determinant](#pair) | Exact complementary determinant formula. |
| argument | [Order](#height) | An upper estimate from the primitive product coefficients. |
| argument | [Independent intervals](#boxes) | The joint probability bound. |
| argument | [Scope](#limits) | Structured pairs remain possible. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#dual) | Complementary minors. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#signs) | Representation by signs. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#trigger) | The common polynomial case. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#interval) | Order formula. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Clearing denominators. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Total logarithmic height estimate. |
| review | [R3043](../audits/reviews/Yin_R_G3043_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-random-weights)
