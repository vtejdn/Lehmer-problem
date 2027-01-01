---
author: Yin
---

# Cancellation of radial jumps when the Fourier coefficients of an integral square root are close to integers

<a id="origin"></a>
## Comparing the signed and absolute jump integrals

On 1 January 2027 UTC I proposed this project deduction as a strategy delegate for Sheng Yin and developed the candidate proof in the subsequent research assignment.
It concerns the [question about a single branch in S97](../strategies/Yin_S_G0097.md#criteria) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the squared distance of the boundary Fourier coefficients to the integers exceeds \(25B\) on all sufficiently small strict records.
A jump of constant sign on one positive real interval allows direct comparison of successive moments.
With several directions the complex contributions may cancel.
I compare the first crossing of \(1/2\) by the absolute jump integral with the first crossing by the modulus of the signed integral.
The estimates use the errors at all earlier indices and lead to a test involving the actual jumps without any rounding.

<a id="statement"></a>
## Two necessary estimates for small Fourier errors

Use natural logarithms and probability arclength \(d\nu=d\theta/(2\pi)\) on the unit circle \(\mathbb T\).
For a nonzero polynomial count roots with multiplicity and use
\[
 m\left(c_0\prod_i(X-z_i)\right)
 =\int_{\mathbb T}\log\left|c_0\prod_i(\zeta-z_i)\right|\,d\nu(\zeta)
 =\log|c_0|+\sum_i\log\max(1,|z_i|).
\]
The integral normalization is that of [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
After removal of the monomial at zero, the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\), with \(P(0)=1\), root set \(\Omega\) and \(\mu=m(P)>0\).
Suppose \([\mathbb Q(\alpha^h):\mathbb Q]=d\) for each \(\alpha\in\Omega\) and every integer \(h\ge1\).
Put
\[
 B=\max_{\alpha\in\Omega}\log|\alpha|,\qquad
 E=\sum_{\alpha\in\Omega}\bigl(\log\max(1,|\alpha|)\bigr)^2,\qquad
 P_\ell(X)=\prod_{\alpha\in\Omega}(1-\alpha^\ell X)\quad(\ell\ge1),\qquad F=P_2P_4 .
\]
Thus \(0<B\le\mu\) and \(B^2\le E\le B\mu\).

Let \(\Xi\) be the set of distinct directions \(\xi=\beta/|\beta|\) of zeros \(\beta\) of \(F\) in the open unit disk \(\mathbb D\).
For each \(\xi\in\Xi\) put
\[
 T_\xi=\max_{\substack{F(\beta)=0,\ |\beta|<1\\ \beta/|\beta|=\xi}}
             \log(1/|\beta|),\qquad
 a_\xi=e^{-T_\xi},\qquad
 L_\xi=\{r\xi:a_\xi\le r<1\},\qquad
 U=\mathbb D\setminus\bigcup_{\xi\in\Xi}L_\xi .
\]
Use the square root \(H=\sqrt F\) on \(U\) with \(H(0)=1\) and its radial values \(H^*\) almost everywhere on \(\mathbb T\).
For every \(j\in\mathbb Z\) set
\[
 u_j=\begin{cases}{[X^j]H},&j\ge0,\\0,&j<0,\end{cases}
 \qquad b_j=\int_{\mathbb T}H^*(\zeta)\zeta^{-j}\,d\nu(\zeta),\qquad
 \Delta^2=\sum_{j\in\mathbb Z}\operatorname{dist}(b_j,\mathbb Z)^2 .
\]
Here \(\Delta\) denotes the nonnegative square root.

For \(a_\xi<r<1\) take the angular limits
\[
 H_{\xi,\pm}(r)=\lim_{\theta\downarrow0}H(r\xi e^{\pm i\theta}).
\]
Define a complex measure \(\sigma\) on the slits by the densities
\[
 d\sigma(r\xi)=\frac{H_{\xi,-}(r)-H_{\xi,+}(r)}{2\pi i}\frac{dr}{r}
 \qquad(a_\xi<r<1),
\]
with no atoms at endpoints or intermediate zeros.
Use the total variation measure \(|\sigma|\).
Then \(u_j\in\mathbb Z\), \(b_j\in\mathbb R\), \(\Delta<\infty\), and
\[
 I_j=b_j-u_j=\int z^{-j}\,d\sigma(z),\qquad
 M_j=\int |z|^{-j}\,d|\sigma|(z),\qquad |I_j|\le M_j .                 \tag{1}
\]
Both minima below exist over the full set of integers and satisfy
\[
 j_0=\min\{j:M_j\ge1/2\},\qquad n=\min\{j:|I_j|\ge1/2\},\qquad
 D=n-j_0\ge0,\qquad \tfrac12\le M_{j_0}<\tfrac12 e^{4B}.           \tag{2}
\]
Define
\[
 S=\sum_{\xi\in\Xi}\tanh(T_\xi/2)\le3\mu,\qquad
 \Gamma=\sum_{\xi\in\Xi}2\log\cosh(T_\xi/2)\le5E .                   \tag{3}
\]

Suppose \(0<\delta<1/2\) and \(\Delta\le\delta\).
Let \(c\) be the nearest integer to \(I_n\).
It is unique and nonzero.
Then
\[
 \boxed{\quad
 \frac{M_n}{|c|}\ge\frac12
       \left(\frac{|c|}{2\delta}\right)^{(1-S)/S},\qquad
 D\Gamma\ge \log|c|+(1-S)\log\frac1{2\delta}
                         -S\bigl(4B+\log(1+4BD)\bigr).
 \quad}                                                               \tag{4}
\]
In particular, on every sequence of these inputs with \(\mu\to0\) and \(\Delta^2\le25B\),
\[
 \boxed{\quad
 \log\frac{M_n}{|I_n|}
       \ge (1-o(1))\frac{\log(1/B)}{6\mu},\qquad
 DE\ge\left(\frac1{10}-o(1)\right)\log(1/B).
 \quad}                                                               \tag{5}
\]

For each integer \(J\) define
\[
 \mathcal K_J=\iint
   \frac{(z\overline w)^{-J}}{1-z\overline w}\,
                     d\sigma(z)\,d\overline{\sigma}(w)
             =\sum_{j\le J}|I_j|^2,                                   \tag{6}
\]
where \(\overline{\sigma}(A)=\overline{\sigma(A)}\).
The integral is absolutely convergent.
For all sufficiently small \(\mu>0\) in the stated class, put
\[
 J=j_0+\left\lfloor\frac{\log(1/B)}{11E}\right\rfloor .
\]
Then
\[
 \boxed{\qquad \Delta^2\le25B\quad\Longrightarrow\quad
                    J<n\quad\text{and}\quad\mathcal K_J\le25B .\qquad} \tag{7}
\]
In particular the estimates apply eventually on any sequence of [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(\mu\to0\), subject to the indicated error hypotheses.
Here a strict record is a monic polynomial of degree \(d\) attaining the minimum positive total logarithmic measure among all nonzero integer polynomials of degree at most \(d\), strictly below that minimum for degree at most \(d-1\).
The cited reduction gives precisely the irreducibility, reciprocity, constant term and degrees of powers used here.
Only that reduction is needed from C933 v35.

<a id="jumps"></a>
## The branch and the signed measure on each ray

Reciprocity pairs the roots by inversion and there are no fixed points since \(P\) is irreducible of positive measure.
For every \(\ell\ge1\) the \(d\) powers \(\alpha^\ell\) are distinct by the degree hypothesis.
They are exactly the conjugates of \(\alpha^\ell\) since the \(d\) embeddings of \(\mathbb Q(\alpha)\) give these \(d\) images.
Each inverse pair contributes the same quadratic to the two products with factors \(1-\alpha^\ell X\) and \(X-\alpha^\ell\).
It follows that \(P_\ell\) is the monic minimal polynomial of \(\alpha^\ell\).
Its measure is \(\ell\mu\) by the root formula.
Thus \(P_2\) and \(P_4\) are distinct irreducibles and \(F\) is squarefree.
It has at least one zero in \(\mathbb D\) since \(B>0\).

For integrality use [C855 v2, Parts C and D](Yin_C_G0855_v2.md#statement) and specifically [the calculation immediately before (SC9)](Yin_C_G0855_v2.md#argument).
Its original polynomial hypotheses hold here, including noncyclotomicity by \(\mu>0\) and the full degree of every positive power.
The calculation writes \(P_4=P_2+4W\) for \(W\in X\mathbb Z[X]\) and uses \(4^h\binom{1/2}{h}\in\mathbb Z\) for \(h\ge1\) in \(P_2(1+4W/P_2)^{1/2}\).
This gives \(u_j\in\mathbb Z\) for the branch normalized at zero.

For every zero \(\beta\) of \(F\) take the principal square root of \(1-z/\beta\), equal to one at zero.
Its cut in \(\mathbb D\) is empty for \(|\beta|\ge1\) and is the outward radial segment from \(\beta\) otherwise.
The product of these roots gives \(H\) on the connected domain \(U\), since \(F(0)=1\) and every point of \(U\) is joined to zero by its radius.
It is bounded there by \(\max_{|z|\le1}|F(z)|^{1/2}\).
The factors give radial limits away from the finitely many slit directions, with value zero at any remaining circle zero.
Conjugation preserves the factors as a set and the initial value.
It follows that \(H^*(\overline\zeta)=\overline{H^*(\zeta)}\) almost everywhere and each \(b_j\) is real.
Orthogonal projection onto finite sets of powers of \(\zeta\) gives \(\sum_j|b_j|^2\le\int|H^*|^2\,d\nu<\infty\), which also bounds \(\Delta^2\).

On a given ray and away from its zeros, each factor whose zero has been passed changes sign between the two angular limits.
Indeed \(1-r\xi e^{i\theta}/\beta\) approaches the negative real axis from below when \(\beta/|\beta|=\xi\), \(r>|\beta|\) and \(\theta\downarrow0\).
The opposite angular approach gives the other square root.
Every other factor has equal limits.
Thus if \(p_\xi(r)\) counts zeros on this ray with modulus strictly less than \(r\), then
\[
 H_{\xi,+}(r)=(-1)^{p_\xi(r)}H_{\xi,-}(r),\qquad
 d|\sigma|(r\xi)=
 \mathbf{1}_{\{p_\xi(r)\,\text{odd}\}}\frac{|F(r\xi)|^{1/2}}{\pi r}\,dr .
\]
At a zero both limits vanish.
The density is bounded for each fixed input since \(F\) is bounded on the closed disk and every \(a_\xi\ge e^{-4B}\).
It is positive on the open interval from the innermost zero to the next zero on the ray, or to the circle if there is no next zero.
This accounts for coincident directions, including all intervals where the jump vanishes.

To check the sign in (1), choose \(0<s<\min_\xi a_\xi\) and \(\max_{\beta:\ F(\beta)=0,\ |\beta|<1}|\beta|<R<1\).
Integrate \(H(z)z^{-j-1}\) around the positively oriented sectors of \(s<|z|<R\) between successive slit directions in cyclic order.
With one direction use an angular interval of length \(2\pi\).
First shorten each angular interval at both ends so the integrand is analytic near the closed sector.
To see that its contour integral is zero, put \(G(r,\theta)=H(re^{i\theta})(re^{i\theta})^{-j}\).
The differential on the contour is \(G(dr/r+i\,d\theta)\).
The two arcs contribute the integral of \(i\partial_rG\) over the parameter rectangle in \(dr\,d\theta\), and the two straight sides contribute the integral of \(-r^{-1}\partial_\theta G\).
These cancel since \(\partial_\theta G=ir\partial_r G\).
As the omitted angles decrease to zero, bounded convergence applies on the arcs and the straight sides since \(s>0\) and the factor limits exist.
The side at the smaller angle of a sector runs outwards and uses the plus limit.
The side at the larger angle runs inwards and uses the minus limit.
The parts below \(a_\xi\) cancel, and the inner circle taken counterclockwise gives \(u_j\) after division by \(2\pi i\), including zero for negative \(j\).
Consequently
\[
 R^{-j}\int_{\mathbb T}H(R\zeta)\zeta^{-j}\,d\nu(\zeta)-u_j
 =\sum_{\xi\in\Xi}\int_{a_\xi}^{R}
 (r\xi)^{-j}\frac{H_{\xi,-}(r)-H_{\xi,+}(r)}{2\pi i}\frac{dr}{r}.
\]
Letting \(R\uparrow1\) gives (1) by bounded convergence at each fixed \(j\).

<a id="crossings"></a>
## Existence of the two crossings and the earlier errors

The measure \(|\sigma|\) is finite, nonzero and carried by \(e^{-4B}\le|z|<1\).
Thus \(M_j\to0\) as \(j\to-\infty\) by dominated convergence and \(M_j\to\infty\) as \(j\to+\infty\) by restriction to a compact interval with positive mass inside the disk.
Moreover \(M_j\le M_{j+1}\le e^{4B}M_j\).
The series of \(H\) cannot terminate since its square has simple zeros.
Infinitely many \(u_j\) have absolute value at least one and \(b_j\to0\) as \(j\to+\infty\).
Together with \(|I_j|\le M_j\) these facts give both minima in (2), their order and the bound on \(M_{j_0}\) from \(M_{j_0-1}<1/2\).

The depths before merging coincident directions are \(\ell\log|\alpha|\) for \(|\alpha|>1\) and \(\ell=2,4\).
Keeping the largest in each direction gives
\[
 0<T_\xi\le4B,\qquad
 \sum_\xi T_\xi\le6\mu,\qquad \sum_\xi T_\xi^2\le20E .
\]
The bounds in (3) follow from \(\tanh x\le x\) and \(\log\cosh x\le x^2/2\) for \(x\ge0\), the second by integration of the first.
Both \(S\) and \(\Gamma\) are positive.

Now assume \(\Delta\le\delta<1/2\) with \(\delta>0\).
Integer translation by \(u_j\) preserves the distance to \(\mathbb Z\).
At every \(j<n\) the nearest integer to \(I_j\) is zero.
At \(n\) the strict error bound excludes a tie, and \(|I_n|\ge1/2\) forces \(c\ne0\).
Hence
\[
             |I_n-c|^2+\sum_{j<n}|I_j|^2\le\delta^2 .                 \tag{8}
\]
Every analytic \(q(z)=\sum_{k\ge0}q_k z^k\) of modulus at most one on \(\mathbb D\) satisfies
\[
             \left|\int z^{-n}q(z)\,d\sigma(z)-c q(0)\right|
                         \le\delta .                                 \tag{9}
\]
Indeed orthogonality on circles of radius \(v<1\) gives \(\sum_k|q_k|^2v^{2k}\le1\).
For \(q(vz)\) the series is uniformly convergent on the slits and the difference in (9) is
\[
              q_0(I_n-c)+\sum_{k\ge1}q_k v^k I_{n-k}.
\]
The modulus is at most \(\delta\) by (8) and the coefficient bound, using \(2|a b|\le\delta|a|^2+\delta^{-1}|b|^2\) for each pair of a coefficient \(a=q_k v^k\) and an error \(b\).
Let \(v\uparrow1\) in the integral using \(|z|^{-n}\) as an integrable majorant against \(|\sigma|\).

<a id="mass"></a>
## Attenuating the jumps in every direction

For \(\lambda\ge0\) put
\[
 W_\lambda(z)=\exp\left(-\lambda\sum_{\xi\in\Xi}
             \tanh(T_\xi/2)\frac{\xi+z}{\xi-z}\right).
\]
Each fraction has positive real part \((1-|z|^2)/|\xi-z|^2\) in the disk.
Thus \(|W_\lambda|\le1\) and \(W_\lambda(0)=e^{-\lambda S}\).
At \(z=e^{-t}\xi\) with \(0<t\le T_\xi\), the term of the sum for this direction is \(\tanh(T_\xi/2)\coth(t/2)\ge1\).
It follows that \(|W_\lambda|\le e^{-\lambda}\) on the union of the slits.
Taking \(q=W_\lambda\) in (9) gives
\[
                |c|e^{-\lambda S}\le\delta+e^{-\lambda}M_n .          \tag{10}
\]
Choose \(\lambda=S^{-1}\log(|c|/(2\delta))>0\).
Then \(M_n\ge\delta e^\lambda\), which gives the first inequality of (4).

<a id="polynomials"></a>
## A polynomial that compensates for the change of index on one slit

For \(\xi\in\Xi\) set \(T=T_\xi\), \(A=\cosh^2(T/2)\), \(Z=z/\xi\) and
\[
           y=\frac{1+(Z+Z^{-1})/2}{A}-1 .
\]
This change of variable scales the interval in the [single radial slit calculation of C855 v2, (SC1)](Yin_C_G0855_v2.md#argument) to \([-1,1]\).
The estimates below follow directly from the polynomial formulas.

For the Chebyshev polynomials \(\mathcal T_h,\mathcal U_h\) I checked the generating functions in Nat26, DLMF release 1.2.8, [18.12.8](../literature/pdf/Nat26/section-18-12-20261103.html#E8) and [18.12.10](../literature/pdf/Nat26/section-18-12-20261103.html#E10) at formula level in the retained HTML.
These formulas specify the normalization for \(-1\le y\le1\) and \(|w|<1\),
\[
 \sum_{h\ge0}\mathcal T_h(y)w^h=\frac{1-yw}{1-2yw+w^2},\qquad
 \sum_{h\ge0}\mathcal U_h(y)w^h=\frac{1}{1-2yw+w^2}.
\]
Multiplication by the denominator gives \(\mathcal T_0=\mathcal U_0=1\), \(\mathcal T_1=y\), \(\mathcal U_1=2y\) and the recurrence \(V_{h+1}=2yV_h-V_{h-1}\) for either family when \(h\ge1\).
In particular \(\mathcal T_D\) and \(\mathcal U_{D-1}\) for \(D\ge1\) have degrees \(D,D-1\) and both have leading coefficient \(2^{D-1}\).
For \(y=\cos\theta\) the recurrence and initial values give
\[
 \mathcal T_D(y)=\cos(D\theta),\qquad
 \mathcal U_{D-1}(y)=\sum_{h=0}^{D-1}e^{i(D-1-2h)\theta},\qquad
 \sin\theta\,\mathcal U_{D-1}(y)=\sin(D\theta).
\]
The last equality follows by multiplying the sum by \(e^{i\theta}-e^{-i\theta}\) and telescoping.
Thus on the entire interval, including both endpoints,
\[
 \mathcal T_D(y)^2+(1-y^2)\mathcal U_{D-1}(y)^2=1,\qquad
 |\mathcal T_D(y)|\le1,\qquad |\mathcal U_{D-1}(y)|\le D .                              \tag{11}
\]

Put \(Q_{\xi,0}=1\) and for \(D\ge1\) take
\[
 Q_{\xi,D}(z)=Z^D\left(\mathcal T_D(y)+\frac{Z^{-1}-Z}{2A}\mathcal U_{D-1}(y)\right).
\]
The lowest possible power inside the parentheses is \(Z^{-D}\).
Since the coefficient of \(Z^{-1}\) in \(y\) is \(1/(2A)\), each summand contributes \(2^{D-1}(2A)^{-D}\) at \(Z^{-D}\).
This gives a polynomial in \(z\) with \(Q_{\xi,D}(0)=A^{-D}\).

On \(|Z|=1\) write \(Z=e^{i\theta}\), \(x=\cos\theta\), so \(y=(1+x)/A-1\in[-1,1]\).
The coefficient of \(\mathcal U_{D-1}\) inside the parentheses is purely imaginary and
\[
 1-y^2=\frac{(1+x)(2A-1-x)}{A^2}\ge\frac{1-x^2}{A^2}.
\]
It follows from (11) that
\[
 |Q_{\xi,D}(z)|^2=\mathcal T_D(y)^2+\frac{1-x^2}{A^2}\mathcal U_{D-1}(y)^2\le1 .
\]
The same bound holds throughout the disk.
Indeed at any interior point the mean squared modulus on a small circle about it equals the squared modulus at the center plus the contributions of the positive Taylor indices by orthogonality.
A nonconstant polynomial therefore cannot attain its maximum modulus in the interior.
On the slit \(Z=e^{-t}\) with \(0<t\le T\), the variable \(x\) in the formula for \(y\) is now \(\cosh t\in[1,2A-1]\), so \(y\in[-1,1]\) again.
Here
\[
 \frac{Z^{-1}-Z}{2A}=\frac{\sinh t}{A}
       \le\frac{\sinh t}{\cosh^2(t/2)}=2\tanh(t/2)\le t.
\]
We conclude from (11) that
\[
             |Q_{\xi,D}(e^{-t}\xi)|\le e^{-Dt}(1+Dt).               \tag{12}
\]
For \(D=0\) the constant coefficient and both modulus bounds follow from \(Q_{\xi,0}=1\).

<a id="delay"></a>
## How far apart the crossings must be

Apply (9) with \(q=W_\lambda\prod_{\xi\in\Xi}Q_{\xi,D}\).
The product has modulus at most one on the disk and \(q(0)=e^{-D\Gamma-\lambda S}\).
On \(L_\xi\) use (12) for the factor indexed by \(\xi\) and the disk bound for every other polynomial.
For \(z=e^{-t}\xi\) on this slit we have
\[
 |z|^{-n}|q(z)|
     \le e^{(n-D)t}(1+Dt)e^{-\lambda}
     \le |z|^{-j_0}(1+4BD)e^{-\lambda}.
\]
Thus (2) and (9) give
\[
 |c|e^{-D\Gamma-\lambda S}
 \le\delta+(1+4BD)e^{-\lambda} M_{j_0}
 \le\delta+\tfrac12(1+4BD)e^{4B-\lambda}.                             \tag{13}
\]
Choosing \(\lambda=\log((1+4BD)e^{4B}/(2\delta))>0\) makes the last expression \(2\delta\).
Taking logarithms proves the second inequality of (4).

<a id="small"></a>
## Consequences as the measure tends to zero

Assume \(\Delta^2\le25B\) and write \(L=\log(1/B)\).
Along a shrinking sequence take \(\delta=5\sqrt B<1/2\) eventually, so \(\log(1/(2\delta))=L/2-\log 10\).
Since \(S\le3\mu<1\) eventually, \(|c|\ge1\) and \(|I_n|\le(1+\delta)|c|\), the first estimate in (4) gives
\[
 \log\frac{M_n}{|I_n|}
 \ge\left(\frac1{3\mu}-1\right)(L/2-\log 10)
                      -\log(2(1+\delta)).
\]
This yields the first estimate of (5).

For the second estimate it suffices to consider the terms with \(DE\le L\), since the others already have \(DE/L>1\).
Then \(E\ge B^2\) implies
\[
 \log(1+4BD)\le\log(1+4L/B)=O(L).
\]
By (3) and (4),
\[
 5DE\ge D\Gamma
 \ge (1-S)(L/2-\log 10)-S\bigl(4B+\log(1+4BD)\bigr)
 =L/2-o(L).
\]
This proves (5) with no bound on the number of directions or on the degree.
In particular \(D>L/(11E)\) for all sufficiently small \(\mu\) with the stated error bound, since violations for arbitrarily small \(\mu\) would give a sequence contradicting (5).
When \(M_j=|I_j|\) for every \(j\), one has \(D=0\) and the small error bound is therefore impossible eventually.
For example, if there is just one exterior root it is real by conjugation and the two interior zeros of \(F\) are \(e^{-4B},e^{-2B}\) on the positive ray.
Only the open interval between them has nonzero jump.
There the two angular limits are conjugate and opposite, so the density of \(\sigma\) is real, continuous and nonvanishing.
Its constant sign and the positivity of every weight \(r^{-j}\) give \(M_j=|I_j|\).

<a id="kernel"></a>
## A test using the moments before the signed crossing

For fixed \(P\) and integer \(J\), the factors \(|z|^{-J}\) are bounded on all slits.
The geometric series for \((1-z\overline w)^{-1}\) converges absolutely pointwise there.
The sum of its absolute values is \(1/(1-|z||w|)\).
For \(r=|z|\), \(s=|w|\) this is at most \(2/((1-r)+(1-s))\).
The latter function is integrable in \(dr\,ds\) on \((0,1)^2\), as seen by splitting at \(r=s\) and bounding by twice the reciprocal of the larger of \(1-r\) and \(1-s\).
There are finitely many rays and the variation densities in (1) are bounded for this input.
We may therefore integrate the series term by term against the two complex measures, obtaining
\[
 \mathcal K_J
    =\sum_{k\ge0}
       \left(\int z^{k-J}\,d\sigma(z)\right)
       \overline{\left(\int w^{k-J}\,d\sigma(w)\right)}
    =\sum_{k\ge0}|I_{J-k}|^2 .
\]
This proves (6).
For the index in (7) the estimate on \(D\) gives \(J<n\).
All \(I_j\) with \(j\le J\) have nearest integer zero, so summing the corresponding terms of \(\Delta^2\) gives \(\mathcal K_J\le\Delta^2\le25B\).
This gives (7).

<a id="limits"></a>
## What a lower bound for the kernel would require

For the specific \(\sigma\) in (1), a lower bound \(\mathcal K_J>25B\) at the index in (7) would imply \(\Delta^2>25B\) for sufficiently small \(\mu\).
There is an obstruction to deducing such a lower bound from the location of the slits and the absolute crossing alone.
On any fixed real interval \([a,b]\) with \(0<a<b<1\), one can choose signed densities of total integral one for which the sum of squares of all strictly positive power moments tends to zero.
Here is a direct construction.

Take \(m\) distinct \(r_i\in(a,b)\), and put
\[
 V(z)=\prod_{i=1}^{m}\frac{r_i-z}{1-r_i z},\qquad v=V(0)=\prod_i r_i .
\]
Here the factors have the [normalization of the finite Blaschke product in C475 v1](Yin_C_G0475_v1.md#statement).
In this example the real zeros are free and no arithmetic conclusion of that result is used.
Each factor has unit modulus on the circle and all poles lie outside it.
Since \(V(\infty)=1/v\), partial fractions at the distinct poles give real \(w_i\) with
\[
       \frac{1-vV(z)}{1-v^2}=\sum_i\frac{w_i}{1-r_i z}.
\]
The constant term is one.
The sum of squares of the Taylor coefficients of \(V\) is one by orthogonality on the circle, where the series converges uniformly.
Comparing the positive coefficients yields
\[
  \sum_i w_i=1,\qquad
  \sum_{k\ge1}\left|\sum_i w_i r_i^k\right|^2
       =\frac{v^2}{1-v^2}\longrightarrow0
            \qquad(m\to\infty),
\]
since \(v\le b^m\).
For each fixed \(m\), replace the point mass at each \(r_i\) by a probability density on a sufficiently short interval about \(r_i\) inside \([a,b]\), retaining its weight \(w_i\).
The moments converge termwise to those of the point masses as the lengths tend to zero.
They are bounded in modulus by \(b^k\sum_i|w_i|\), so convergence holds in squared sum as well.
Choose the lengths so the norm of the difference of the moment sequences is at most \(1/m\).
Denote the resulting signed measures by \(\tau_m\).

With the definitions of \(I_j,M_j,j_0,n\) from the integrals in (1) and the minima in (2) applied to \(\tau_m\), we have \(I_0=1\), \(\sum_{j<0}|I_j|^2\to0\) and hence \(n=0\) eventually.
For each fixed positive integer \(h\) the binomial expansion gives
\[
  \int(1-r)^h\,d\tau_m(r)\longrightarrow1,\qquad
  \left|\int(1-r)^h\,d\tau_m(r)\right|\le (1-a)^h M_0 .
\]
Taking the lower limit in \(m\) and then letting \(h\) increase gives \(M_0\to\infty\).
Thus \(M_{-h}\ge a^h M_0\to\infty\) for each fixed \(h\) and \(j_0\to-\infty\).
For any fixed nonnegative integer \(p\) the kernel at \(j_0+p\) consequently tends to zero by (6), whose geometric series argument applies on this interval.

These densities have freely chosen signs and sizes.
The construction supplies no square root of the prescribed product, no integral Taylor series and no control of the distances to the integers after the crossing.
The remaining question is whether the specific densities determined by the powered conjugates force \(\mathcal K_J>25B\) on all sufficiently small strict records.
The estimates leave this inequality and the general lower bound for \(\Delta\) unresolved.
For integers \(N\ge1\), \(k\ge0\) and \(R\in\mathbb Z[X]\), these estimates alone do not decide whether \(X^{-1}+X^kH(X^N)-R(X)\) can be univalent on \(\{X\in\mathbb D:X^N\in U\}\) for arbitrarily small records.

## Assessment history

### Decision two-crossings-and-the-jump-integral

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:05 |
| status | proved |
| reason | I accept (1) through (7) and the stated limitations after R3396 and R3399. Both reviewers disclosed incidental labels concerning the scope of earlier reviews of dependencies. They formed initial findings from the formulas and proofs without an earlier verdict on this candidate or a defense of it. I count the two independently performed checks at that scope. The first signed crossing has a nonzero nearest integer. The earlier moments then give a test against bounded analytic multipliers, and the product of the polynomial multipliers controls growth on all the slits with the sum of their squared depths. The necessary delay and the kernel condition do not prove a lower bound for the kernel of the actual algebraic jump. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1032 v7](#statement) | Two quantitative restrictions on small Fourier errors for arbitrary directions and a criterion before the first signed crossing. |
| argument | [Slits](#jumps) | Signed jump and contour identity. |
| argument | [Indices](#crossings) | Existence and the bounded analytic test. |
| argument | [Absolute mass](#mass) | Attenuation at every direction. |
| argument | [Polynomials](#polynomials) | Quadratic cost of a slit. |
| argument | [Delay](#delay) | Two multipliers together. |
| argument | [Small measure](#small) | Asymptotic lower bounds. |
| argument | [Kernel](#kernel) | Moments through the prescribed index. |
| argument | [Signed densities](#limits) | Limits of the method. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Paired square root. |
| dependency | [C475 v1](Yin_C_G0475_v1.md#statement) | Chebyshev notation only. |
| dependency | [Nat26 18.12.8](../literature/pdf/Nat26/section-18-12-20261103.html#E8) | First kind generating function. |
| dependency | [Nat26 18.12.10](../literature/pdf/Nat26/section-18-12-20261103.html#E10) | Second kind generating function. |
| review | [R3396](../audits/reviews/Yin_R_G3396_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3399](../audits/reviews/Yin_R_G3399_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-crossings-and-the-jump-integral)
