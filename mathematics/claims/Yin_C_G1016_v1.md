---
author: Yin
---

# Content and Mahler measure of a complete norm at conjugate units

<a id="origin"></a>
## From one record to a polynomial in two variables

On 31 December 2026 UTC I proposed the [complete norm in S80](../strategies/Yin_S_G0080.md#mechanism) as a strategy delegate for Sheng Yin and developed this candidate proof on the subsequent assignment under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether a polynomial evaluated at all roots of a strict record can give an integral equation of small total measure to which the [bound from a single disk in C1013 v5](Yin_C_G1013_v5.md#statement) applies.
The [complete rational pullback in C904 v290](Yin_C_G0904_v290.md#statement) uses a polynomial linear in the conjugate.
Here the degree in that parameter may grow.
Two independent copies of the output variables control the content of the product.
To estimate its archimedean logarithm I follow all the roots in the parameter and compare their distances to the original orbit with their speeds in one output variable.

<a id="statement"></a>
## Bounds for the content and the primitive part

Use natural logarithms and total logarithmic Mahler measure \(m\) with Haar probability on each unit circle.
Write \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).
Let \(P\) be a [strict record as in C933 v35, (9)](Yin_C_G0933_v35.md#records) and assume it is a reciprocal unit polynomial.
Thus \(P\) is monic and irreducible in \(\mathbb Z[T]\), reciprocal of degree \(d\ge2\) with constant term one, and has distinct roots \(\alpha_1,\ldots,\alpha_d\).
Its measure \(\mu=m(P)>0\) is the minimum positive measure through degree \(d\) and is strictly smaller than the minimum through degree \(d-1\).
We use \(d\to\infty\) and \(\mu\to0^+\) only in the assertions about shrinking sequences.
By the same reduction, failure of a uniform gap would supply such a sequence, with every positive power of a root retaining degree \(d\).

Write \(Z=(X,Y)\), allowing \(Y\) to be absent.
Take a Laurent polynomial with integer coefficients of greatest common divisor one, irreducible over \(\mathbb Q\) in the Laurent ring.
Translate its support by a monomial so that the minimum exponent in each variable is zero, and write the result as
\[
 F(T,Z)=\sum_{j=0}^r A_j(Z)T^j,\qquad A_0 A_r\ne0,\qquad r\ge1 .
\]
Require positive width in at least one output variable and call the chosen variable \(X\).
Its width \(L=\deg_X F\ge1\) is the difference of the largest and smallest \(X\)-exponents before translation.
The other output width is unrestricted.
The translation preserves \(m(F)\) and changes the complete norm only by a Laurent monomial and a sign since the product of the original roots is a unit.
Put
\[
 I=m(F),\qquad D(Z)=\prod_{i=1}^d F(\alpha_i,Z),\qquad
 c=\operatorname{cont}(D),\qquad D_0=D/c,
\]
where the content is the positive greatest common divisor of all integer coefficients.
The product is nonzero and integral.
We count all repeated factors.

For every \(r\) the content satisfies
\[
 \boxed{\log c\le 2rI+\sqrt{2rI\log|\operatorname{disc}P|}.}          \tag{1}
\]
For any \(\lambda\in\mathbb Q^\times\) such that \(\lambda^dD\) is integral, a uniform bound \(m_Z(\lambda F(t,Z))\le\epsilon\) on \(|t|=1\) implies
\[
 \begin{aligned}
 \epsilon &\ge I-\frac{2rI+\sqrt{2rI\log|\operatorname{disc}P|}}d,\\
 m(D_0)&\le m(\lambda^d D)\le d\epsilon+r\mu .
 \end{aligned}                                                       \tag{2}
\]
These estimates use no bound on either output width.

To compare the measures at the actual conjugates, take \(1\le r\le d\) and put
\[
 B=d(\log(2d)+\mu),\qquad U=r\big(I+\log(2drL)\big).
\]
Then
\[
 \boxed{\big|m(D_0)-dI-r\mu\big|\ll U+\sqrt{BU}.}                    \tag{3}
\]
All implied constants are absolute.
There is no uniform circle hypothesis in (3).
The [contact estimate (10)](#contact) bounds the mean sum of the positive logarithms of inverse distances to the orbit, retaining the measure of a derivative resultant.

Along a shrinking sequence assume in addition that the exponent differences of \(F\) in all its variables span a real vector space of dimension at least two.
Then \(I\gg1/\log(2r)\).
If \(r\log(2r)\log(2d)=o(d)\), the lower bound on \(\epsilon\) in (2) is at least \((1-o(1))I\).
In particular no sequence of these families and common scalars with \(\epsilon\ge0\) can give \(d\epsilon+r\mu=o(1)\) by the uniform estimate.
For the comparison at the conjugates alone, the condition
\[
       r\log^2(2r)\log(2d)\log(2drL)=o(d)                           \tag{4}
\]
implies \(m(D_0)\ge(1-o(1))dI\), which tends to infinity.
The examples at [degree \(d-1\)](#difference) and [in two output variables](#split) describe failures of extension and of the proposed disk construction.

<a id="inputs"></a>
## Normalization and polynomial identities

I use [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the integral convention and logarithmic integrability of nonzero Laurent polynomials.
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope)
\[
           m\left(a\prod_j(T-b_j)\right)=\log|a|+\sum_j\log^+|b_j|
\]
follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) by removing any zero roots and using the constant coefficient at the center.
It includes boundary zeros.
Successively taking the leading coefficient in each variable gives \(m(H)\ge0\) for any nonzero integral Laurent polynomial \(H\).
In particular \(\log\operatorname{cont}(H)\le m(H)\).
For product integrals I use [Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201](../audits/literature/Tao11/Yin_U001.md#fubini) for nonnegative Borel functions, applied to each part of integrable real functions.
All tori here have finite measure and a nonzero polynomial has a null zero set there by induction on the number of variables.
I use the cited source statements at the indicated local inspection scopes without a new review of their proofs.

For polynomials \(E,A\) in \(T\) use the [determinant calculation in C954 v1](Yin_C_G0954_v1.md#comparison).
If \(E\) has degree \(n\), leading coefficient \(a\) and roots \(b_i\) with multiplicity, we choose the sign of the resultant with formal degree \(k\ge\deg A\) in the second slot to give \(a^k\prod_i A(b_i)\).
Indeed the \(k\) monomial multiples of \(E\) in the determinant give the power of \(a\), and the remaining determinant is multiplication by \(A\) modulo \(E\).
This also explains the extra leading coefficient factors when the second degree drops.
The determinant has integer coefficients in the two coefficient lists.
For the discriminant I use the [polynomial identity in C955 v1](Yin_C_G0955_v1.md#finite), with discriminant one in degree one, and the [bound there, (5)](Yin_C_G0955_v1.md#infinite) attributed to [Mah64, Theorem 1, p. 261](../audits/literature/Mah64/readme.md).
For a degree \(n\) complex polynomial it gives
\[
       \log|\operatorname{disc} E|\le n\log n+(2n-2)m(E).           \tag{5}
\]
Indeed the row at \(b_i\) in the Vandermonde determinant has norm at most \(\sqrt n\max(1,|b_i|)^{n-1}\).
Squaring the volume bound and restoring \(|a|^{2n-2}\) proves (5).

The normalized \(F\) has no variable factor, so it is irreducible in the ordinary rational polynomial ring.
As a polynomial in \(T\) it stays irreducible over \(\mathbb Q(Z)\) by [Gauss's lemma in Hun74, III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), since a common nonconstant factor of its coefficients would divide \(F\).
Also \(F(t,Z)\) is a nonzero polynomial in \(Z\) at every complex \(t\).
Otherwise a common root of the coefficient polynomials in \(T\) would be algebraic and its minimal polynomial would divide \(F\), contrary to positive output width and irreducibility.
Hence \(D=\operatorname{Res}_T(P,F)\) is nonzero and integral.

<a id="copies"></a>
## The resultant at independent output phases

Let \(Z'\) be a second list of indeterminates and put
\[
           S(Z,Z')=\operatorname{Res}_T(F(T,Z),F(T,Z')) .
\]
Choose a complex \(Z\) with \(A_r(Z)\ne0\).
For each of the finitely many roots \(t\) of \(F(T,Z)\), the polynomial \(F(t,Z')\) is nonzero.
Choosing \(Z'\) outside their zero sets and the leading coefficient zero set proves \(S\ne0\).

Here is the extension of [C345 v331, (3)–(4)](Yin_C_G0345_v331.md#energy) to the present lists of output variables.
At a full degree fiber write \(a=A_r(Z)\), let \(\beta_\ell\) be its roots and put
\[
 h_Z=m_T(F(T,Z)),\qquad H_\ell=\max(1,|\beta_\ell|),\qquad
 w_\ell=\beta_\ell/H_\ell^2 .
\]
Primes on symbols indicate the second list.
All sums over roots are symmetric and measurable, as the multiset of roots varies continuously at full degree.
For instance one can isolate the distinct roots by disjoint small circles and use strict comparison on their boundaries under a sufficiently small perturbation, preserving each multiplicity count by [Sha23, notes of 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk).

The reflected distance inequality in C345 v331 gives
\[
 \frac{|\beta_\ell-\beta'_k|}{H_\ell H'_k}
 \le |1-w_\ell\overline{w'_k}|
 \le q^{-1/2}|1-q w_\ell\overline{w'_k}|\qquad(0<q<1).
\]
In the product over all pairs, the leading coefficients in \(S\) combine with the \(H\)'s to give \(r(h_Z+h_{Z'})\) in the logarithm.
Integrate with independent Haar phases in the two lists.
The absolutely convergent expansion of the last logarithm and independence give
\[
 0\le \sum_{n\ge1}\frac{q^n}{n}
       \left|\mathbb E_Z\sum_\ell w_\ell^n\right|^2
       \le 2rI-m(S)-\frac{r^2}{2}\log q .
\]
Indeed the absolute series is bounded by \(r^2\sum_{n\ge1}q^n/n\), and \(\mathbb E_Z h_Z=I\).
Letting \(q\) tend to one on the right gives
\[
                  \log\operatorname{cont}(S)\le m(S)\le 2rI.        \tag{6}
\]

<a id="finite"></a>
## Simultaneous depths at a prime

Fix a rational prime \(p\).
I realize the coefficient minima for the two copies by two simultaneous specializations.
This gives a common finite extension in which the roots of both copies can be counted in the same disks.
Use the [valuation normalization in BGH21, arXiv v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization), so \(v=\operatorname{ord}_{\mathfrak p}/e_{\mathfrak p}\) and \(v(p)=1\).
Write \(v(0)=+\infty\).

Take the list of nonzero polynomials consisting of \(D\), the nonzero \(A_j\), and the nonzero coefficients in \(W\) of \(F(\alpha_i+W,Z)\) for every \(i\).
Include the same list in \(Z'\) and also \(S(Z,Z')\).
Choose \(N\) coprime to \(p\) larger than the total degree of the product of this list.
Take a number field containing the \(\alpha_i\), the \(N\)-th roots of unity and the roots of all nonzero positive degree fibers obtained by substituting \(N\)-th roots of unity for the output coordinates.
There are only finitely many polynomials to split, as in [Mil22, Kea Books edition, Proposition 2.7, p. 31](../audits/literature/Mil22/readme.md#finite-splitting-field).
Choose a prime of its integer ring above \(p\), which exists since \(1/p\) is not integral and a maximal ideal containing \(p\) contracts to \((p)\) in \(\mathbb Z\).

Divide each listed polynomial by a coefficient of least valuation and reduce.
The product of the reductions is nonzero.
The reductions of the \(N\)-th roots of unity are distinct since \(x^N-1\) splits and has no repeated root in residue characteristic \(p\).
By the univariate root bound applied successively in the coordinates, that product is nonzero somewhere on the grid.
Fix such a choice \(z,z'\) of lifts from the grid.
Every original polynomial on the list now has value of valuation equal to its least coefficient valuation.
In particular both specialized polynomials in \(T\) have full degree and coefficient minimum zero by integer primitivity.
We also have \(v(D(z))=v(c)\) and \(v(S(z,z'))=v(\operatorname{cont}(S))\).

Write the roots, with multiplicity, of these two specializations as \(b_\ell,b'_k\) and their leading coefficients as \(a,a'\).
For a polynomial \(\sum_j q_j W^j\) the minimum \(\min_j(v(q_j)+ju)\) is additive on products for every real \(u\ge0\).
In each factor take the least index attaining its minimum.
At the sum of those indices just one contributing pair attains the sum of the minima, so no cancellation raises it.
This is the weighted version of the [coefficient calculation in C345 v919](Yin_C_G0345_v919.md#content).
In particular
\[
          v(a)+\sum_\ell\min(0,v(b_\ell))=0,
          \qquad v(a')+\sum_k\min(0,v(b'_k))=0 .                   \tag{7}
\]
For \(F(\alpha_i+W,z)\) the weighted minimum is
\[
             v(a)+\sum_\ell \min\{u,v(b_\ell-\alpha_i)\}.
\]
It agrees at every \(u\) with that of the other copy by our selection of the coefficients.
The right derivatives therefore give equal counts of \(b_\ell\) and \(b'_k\) in every disk \(v(x-\alpha_i)>u\).

For each \(u>0\) take the distinct such disks and in each let \(n\) be the number of original roots and \(b\) the common count from each copy.
Distinct disks at this depth are disjoint by the valuation inequality.
Let \(\mathcal J\) denote summation over the disks, integration in \(du\) on \(u>0\), and summation over the primes with weights \(\log p\).
Each prime uses its own choice of the preceding grid.
Then
\[
 \mathcal J(nb)=\log c,\qquad
 \mathcal J(n(n-1))=\log|\operatorname{disc}P|,\qquad
 \mathcal J(b^2)\le\log\operatorname{cont}(S).                      \tag{8}
\]
In fact the \(\alpha_i\) are units, so \(v(\alpha_i-b_\ell)\) has negative part exactly \(-\min(0,v(b_\ell))\).
By (7) those parts cancel the leading coefficient in \(v(F(\alpha_i,z))\).
The positive parts give the first depth integral, and the ordered distinct original pairs give the second since \(P\) is monic.
For the third integral the resultant has valuation
\[
 \sum_{\ell,k}\big(v(b_\ell-b'_k)
              -\min(0,v(b_\ell))-\min(0,v(b'_k))\big)
\]
by (7).
Each summand is nonnegative.
A pair counted by \(b^2\) lies in a disk about a unit at positive depth, hence consists of two units whose difference has valuation exceeding that depth.
Its integrated contribution is at most the corresponding summand.
The three sums are finite by these comparisons with nonzero integers.

Use \(n\le1+\sqrt{n(n-1)}\) and \(b\le b^2\) in (8).
Cauchy–Schwarz gives
\[
  \log c\le \mathcal J(b^2)
      +\sqrt{\log|\operatorname{disc}P|\,\mathcal J(b^2)} .
\]
Together with (6) this proves (1).

<a id="circle"></a>
## One rational scalar and the full parameter circle

Writing \(\lambda\) in lowest terms, integrality of \(\lambda^dD\) forces the \(d\)-th power of its denominator to divide \(c\).
Thus \(-d\log|\lambda|\le\log c\), and \(\lambda^dc\) is a nonzero integer.
Integrating the uniform hypothesis gives \(I+\log|\lambda|\le\epsilon\), proving the lower estimate in (2).

For \(|t|<1\) use the [Poisson calculation in C954 v1](Yin_C_G0954_v1.md#smoothing) and its [interior evaluation inequality](Yin_C_G0954_v1.md#averages) on the polynomial \(\lambda F(T,Z)\) at almost every fixed \(Z\).
Its log modulus at \(t\) is at most the Poisson mean of the boundary logarithm.
Indeed each inner root \(b\) uses \(|t-b|\le|1-\bar b t|\), and the outer and boundary factors give equality.
The bounded Poisson density at fixed \(t\) permits integration in \(Z\).
The density has mass one, so \(m_Z(\lambda F(t,Z))\le\epsilon\).
For \(|t|>1\) apply this argument at \(1/t\) to \(T^r\lambda F(1/T,Z)\), whose boundary hypothesis follows by inversion.
The resulting upper bound is \(\epsilon+r\log^+|t|\) everywhere, including the given circle.
Summing at the \(\alpha_i\) and using \(|\lambda^dc|\ge1\) proves the rest of (2).

<a id="contact"></a>
## Distances to the moving roots

Set
\[
 G=X\partial_XF,\qquad R=\operatorname{Res}_T(F,G),\qquad
 \Delta=\operatorname{disc}_T F ,
\]
using formal degree \(r\) for \(G\).
Separability gives \(\Delta\ne0\).
If \(F\) divided \(G\) over \(\mathbb Q(Z)\) in \(T\), it would divide \(G\) in the rational polynomial ring by primitivity in \(T\).
Since \(G\ne0\), the degrees in each variable would force a constant quotient, impossible since the \(X\)-exponents include zero and \(L>0\).
Thus \(R\ne0\).
In particular both \(m(R)\) and \(m(\Delta)\) are nonnegative.
By (5),
\[
                  m(\Delta)\le r\log r+2(r-1)I .                    \tag{9}
\]

Return to the complex fiber notation of [the independent copies](#copies).
Off the zero sets of \(A_0 A_r R\Delta D\), define
\[
 \delta_\ell=\min_i|\beta_\ell-\alpha_i|,\qquad
 M_\ell=\log^+(1/\delta_\ell),\qquad M=\sum_\ell M_\ell .
\]
I claim
\[
 \boxed{\mathbb E_Z M\le
    2r\log(64drL)+2m(\Delta)+4I-2m(R).}                              \tag{10}
\]
The following calculation adapts the method of [counting angular crossings and using a derivative resultant](Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed) to both real coordinates of every root.

Fix \(Y=y\) on the circle outside the null set where any of the excluded polynomials vanishes identically in \(X\).
When \(Y\) is absent omit this choice and the argument \(y\) below.
There are finitely many excluded points on the \(X\)-circle.
Cut at these points and at one additional point, and write \(X=e^{it}\).
On each open arc the simple roots can be followed differentiably.
Indeed the disjoint disk argument above gives a unique continuous local root in each disk.
Taking differences in the polynomial equation and dividing by the parameter increment gives
\[
             \dot\beta_\ell=-iG(\beta_\ell,Z)/F_T(\beta_\ell,Z).
\]
Here \(F_T\) denotes the partial derivative.
Local labels extend along the arc by continuing over compact subintervals where the leading coefficient and discriminant stay nonzero.
The speeds \(v_\ell=|\dot\beta_\ell|/H_\ell^2\) are positive.
The product of the moduli of \(F_T\) at the roots is \(|a|^{2-r}|\Delta|\), and the corresponding product for \(G\) is \(|R|/|a|^r\).
Since \(h_Z=\log|a|+\sum_\ell\log H_\ell\), this gives
\[
               \prod_\ell v_\ell=\frac{|R|}{|\Delta|}e^{-2h_Z}.     \tag{11}
\]

For real \(u\), a root on \(\Re T=u\) gives a common zero in \(T\) of
\[
     F(T,X,y),\qquad X^L F(2u-T,X^{-1},\bar y).
\]
Indeed \(2u-T=\bar T\) there and \(F\) has real coefficients.
For \(\Im T=u\) replace \(2u-T\) by \(T-2iu\).
The resultant in each case has degree at most \(2rL\) in \(X\) by its determinant.
Each resultant is nonzero as a polynomial in \(X\) for all but finitely many \(u\).
At a fixed regular \(X\) on the circle a common root would require \(2u=\beta_j+\bar\beta_k\) or \(2iu=\beta_j-\bar\beta_k\) for some pair of roots at that \(X\).
Both polynomials have full degree there.
Thus for almost every level each real coordinate takes that value at most \(2r^2L\) times over the regular arcs and all branches, allowing up to \(r\) roots at each \(X\).

For either real projection \(\rho\), put
\[
 W_\rho(u)=\frac{1+\sum_i |u-\rho(\alpha_i)|^{-1/2}}{\max(1,|u|)^2}.
\]
Its integral on the real line is at most \(4+8d\) by splitting each singular term at distance one from its center.
For \(u=\rho(\beta_\ell)\) we have \(H_\ell^{-2} e^{M_\ell/2}\le W_\rho(u)\).
Use \(|\dot\beta_\ell|\le|\Re\dot\beta_\ell|+|\Im\dot\beta_\ell|\).
For each projection integrate on the countably many open intervals where its derivative is nonzero by the ordinary substitution \(u=\rho(\beta_\ell(t))\).
The complement contributes zero for that derivative in the original weighted integral, including constant coordinate arcs.
One may exhaust the intervals from within and truncate the nonnegative majorants.
The level count now gives
\[
       \mathbb E_Z\sum_\ell v_\ell e^{M_\ell/2}
       \le \frac{2\cdot 2r^2L}{2\pi}(4+8d)\le64dr^2L .
\]
This bound holds first in \(t\) for each allowed \(y\), hence on the output torus.
All symmetric sums used here are measurable by local labeling, and we may set them to zero on exceptional fibers.
The log of the product in (11) is integrable since \(R,\Delta\) have integrable logarithms and \(h_Z\) is integrable.
Apply the arithmetic and geometric mean inequality to the \(r\) positive summands and then the concavity of the logarithm in \(Z\).
In detail, if \(V\) is their arithmetic mean, then
\[
             \tfrac12 M+\log|R|-\log|\Delta|-2h_Z\le r\log V.
\]
The positive part of \(\log V\) is integrable by the preceding bound, and the left side is bounded below by an integrable function.
Thus \(M\) is integrable and \(\mathbb E_Z\log V\le\log\mathbb E_Z V\le\log(64drL)\) proves (10).
In particular \(\mathbb E_Z M\ll U\) by (9).

<a id="energy"></a>
## A joint comparison by logarithmic energy

Use the [signed energy inequality in C345 v172](Yin_C_G0345_v172.md#disk) as in the [comparison at one point in C904 v290](Yin_C_G0904_v290.md#energy).
Write \(\nu(z,s)\) for uniform probability on the circle with center \(z\) and radius \(s>0\), \(\omega=\nu(0,1)\), and
\[
 \mathcal E(\sigma,\tau)=-\iint\log|x-y|\,d\sigma(x)d\tau(y).
\]
The potential of \(\nu(z,s)\) is \(-\log\max(s,|x-z|)\) by the one-variable formula.
All circle pairs have finite energy by this formula and boundedness of the positive part of the logarithm on compact sets.
The energy of a circle with itself is \(-\log s\).
For circles with centers \(z,w\) and radii \(s,t\) the energy is at most \(-\log\max(s,t,|z-w|)\) by averaging in either order.
It equals \(-\log|z-w|\) when \(s+t<|z-w|\).

For clarity, positivity on the signed sums used here also follows directly.
If \(\sigma=\sum_j c_j\nu(z_j,s_j)\) has real coefficients summing to zero, its potential \(V_\sigma\) is locally Lipschitz, is \(O(1/|x|)\) at infinity and has gradient \(O(1/|x|^2)\) there by cancellation.
Integrate its gradient against that of each circle potential in polar coordinates centered at \(z_j\).
After division by \(2\pi\) the integral is the angular mean of
\(\int_{s_j}^{\infty}-\partial_\rho V_\sigma(z_j+\rho e^{it})\,d\rho\),
which is the mean of \(V_\sigma\) on that circle.
The radial functions are piecewise smooth on bounded intervals and the gradient products are absolutely integrable by the decay at infinity.
Summing with coefficients \(c_j\) gives \(\mathcal E(\sigma,\sigma)=(2\pi)^{-1}\int|\nabla V_\sigma|^2\ge0\).
Applying this to real linear combinations gives Cauchy–Schwarz.

We first bound the cost of close pairs within the original list.
For any center \(z\) the mean \(b(z,s)\) of \(\log^+|x|\) on its circle is between \(\log^+|z|\) and \(\log^+|z|+s\), since the log mean is \(\log\max(|z|,s)\) and \(\log^+|\cdot|\) is 1-Lipschitz.
Use the nonnegative energy of \(\sum_i\nu(\alpha_i,1/d)-d\omega\).
The preceding upper estimate for each distinct pair and the monic discriminant identity give
\[
 K=\sum_{i\ne j}\log^+\frac1{d|\alpha_i-\alpha_j|}
 \le d\log d-\log|\operatorname{disc}P|+2d(\mu+1)\ll B .             \tag{12}
\]
The pairs are ordered.

For a regular fiber take
\[
 e_i=\min_\ell|\alpha_i-\beta_\ell|,\qquad
 s_i=\tfrac14\min(d^{-1},e_i),\qquad
 t_\ell=\tfrac14\min(d^{-1},\delta_\ell).
\]
Then
\[
 \sum_i\log(1/s_i)\le d\log(8d)+M+K,\qquad
 \sum_\ell\log(1/t_\ell)\le r\log(4d)+M .                            \tag{13}
\]
For the first inequality assign \(i\) to a nearest \(\beta_\ell\).
Within each nonempty group select an index \(j\) minimizing its distance to that root.
The excess over \(\log(4d)\) for the selected index is at most \(M_\ell\).
Every other index in the group satisfies \(|\alpha_i-\alpha_j|\le2e_i\), so its excess is at most \(\log2+\log^+(1/(d|\alpha_i-\alpha_j|))\).
Each such ordered pair occurs at most once.
The second inequality follows directly from the radii.

Put
\[
 \xi=\sum_i\nu(\alpha_i,s_i)-d\omega,\qquad
 \eta=\sum_\ell\nu(\beta_\ell,t_\ell)-r\omega,\qquad
 b_i=b(\alpha_i,s_i),\quad b'_\ell=b(\beta_\ell,t_\ell).
\]
All opposite circles have radii summing to at most half the center distance.
Hence
\[
 \begin{aligned}
 \mathcal E(\xi,\eta)
 &= -\sum_{i,\ell}\log|\alpha_i-\beta_\ell|
                 +r\sum_i b_i+d\sum_\ell b'_\ell\\
 &= d h_Z+r\mu-\log|D(Z)|+E_Z,\qquad 0\le E_Z\le r/2 .               \tag{14}
 \end{aligned}
\]
Here \(\log|D(Z)|=d\log|a|+\sum_{i,\ell}\log|\alpha_i-\beta_\ell|\).
The error bound uses \(\sum_i s_i\le1/4\) and \(\sum_\ell t_\ell\le r/(4d)\).

By (12)–(13) and the circle pair estimates,
\[
 \mathcal E(\xi,\xi)\le d\log(8d)+M+K-\log|\operatorname{disc}P|
                              +2d(\mu+1/4)\ll B+M .
\]
For the moving list keep the leading coefficient in the discriminant.
Using \(\sum_\ell b'_\ell\le h_Z-\log|a|+r/(4d)\) gives
\[
 \begin{aligned}
 \mathcal E(\eta,\eta)
 &\le r\log(4d)+M-\log|\Delta|+(2r-2)\log|a|+2r\sum_\ell b'_\ell\\
 &\le r\log(4d)+M-\log|\Delta|+2r h_Z-2\log|a|+r^2/(2d).
 \end{aligned}                                                       \tag{15}
\]
Only after integration may we discard \(-2\log|a|\) and \(-\log|\Delta|\) by nonnegativity of the measures of the two integer polynomials.
This also covers \(r=1\).
Since \(r\le d\), (10) gives mean energies \(O(B+U)\) and \(O(U)\), respectively.
Cauchy–Schwarz for the signed measures and then for the output phases bounds the mean absolute value of (14) by \(O(\sqrt{(B+U)U})\).
As \(r\ll U\), this gives \(|m(D)-dI-r\mu|\ll U+\sqrt{BU}\).
Finally \(m(D_0)=m(D)-\log c\), and (1) with (5) bounds \(\log c\) by the same order of magnitude.
This proves (3).

<a id="width"></a>
## Which polynomial admits the width bound?

Let \(k\ge2\) be the dimension of the span of the exponent differences of \(F\).
The [bound (1) of C954 v4](Yin_C_G0954_v4.md#statement) is stated for an absolutely irreducible polynomial whose exponent differences generate the full lattice in the chosen coordinates.
Apply the [rational descent there](Yin_C_G0954_v4.md#lattice) to our primitive rationally irreducible \(F\).
Its \(s\) geometric factors, normalized by monomials and a chosen vertex coefficient, form one orbit with multiplicity one.
They have the same support, and multiplication of leading forms gives the Newton polytope of \(F\) up to translation by dilating one factor's polytope by \(s\).
Thus each factor has support dimension \(k\), absolute logarithmic Mahler height \(I/s\) and positive \(T\)-width \(r/s\).
The height here averages over embeddings and includes the finite places.
Passing to a basis of that factor's difference lattice preserves absolute irreducibility and height, and the \(T\)-exponent restricts to an integral functional on it.
Consequently
\[
 \frac I s>
 \frac{1}{1024\left\lceil(128\log(256r/s))^{1/(k-1)}\right\rceil},
 \qquad I\gg\frac1{\log(2r)} .                                      \tag{16}
\]
This argument concerns the parent \(F\).
The specialization and its norm can split, and their factors need their own hypotheses.
The rank one case falls outside (16), as \(F=T-XY\) has \(I=0\) and \(D_0\) equals \(P(XY)\) up to sign.

Divide the loss in the lower bound in (2) by \(I\).
By (5) and (16) it is at most
\[
             2r/d+O\left(\sqrt{r\log(2r)\log(2d)/d}\right)
\]
on a shrinking sequence.
Moreover [AD99, published edition, Theorem 1.6, pp. 145–148](../audits/literature/AD99/Yin_U001.md#ad99-u001) gives \(\mu\gg(\log(3d))^{-3}\) as in [C970 v1](Yin_C_G0970_v1.md#window).
Indeed a root is nonzero and nontorsion, the singleton has degree \(d\) and absolute height \(\mu/d\), and the rank one exponent is three.
I use the inspected statement only.
If \(\epsilon\ge0\) and \(d\epsilon+r\mu=o(1)\), then \(r=o(1/\mu)\), so the relative loss tends to zero and \(d\epsilon\ge(1-o(1))dI\to\infty\), a contradiction.
Under (4) one has \(r\le d\) eventually and
\[
 \frac{U}{dI}\ll \frac rd\big(1+\log(2drL)\log(2r)\big),\qquad
 \frac{BU}{d^2 I^2}\ll\frac rd\log(2d)\log(2drL)\log^2(2r).
\]
Both tend to zero.
Now (3) and \(r\mu\ge0\) give the asserted lower bound.

<a id="difference"></a>
## Omitting one root requires degree at least \(d-1\)

Consider the integral divided difference
\[
 Q(T,X)=\frac{P(T)-P(X)}{T-X},\qquad
 Q(\alpha_i,X)=\frac{P(X)}{X-\alpha_i},\qquad
 \prod_i Q(\alpha_i,X)=P(X)^{d-1}.
\]
The product is primitive of measure \((d-1)\mu\).
Since \(m(T-X)=0\), the measure of \(Q\) equals that of \(P(T)-P(X)\).
At fixed \(X\) on the circle the latter polynomial in \(T\) is monic with constant coefficient \(1-P(X)\).
The two endpoint bounds therefore give
\[
 m(Q)\ge\int\log^+|1-P(X)|\,dX
       \ge\int\log^+|P(X)|\,dX-\log2\longrightarrow\infty .
\]
Indeed [C147 v198, (1)](Yin_C_G0147_v198.md#gap) applied to \(P,1\) forces \(\|\log|P|\|_1\to\infty\) since \(P\) has positive measure and cannot be a finite signed product of binomials \(1-X^n\).
The integral of \(\log^+|P|\) is \((\|\log|P|\|_1+\mu)/2\).
This example compares the two measures for a whole family without any irreducibility assertion for \(Q\).

If \(H(T,X)\in\mathbb C[T,X]\) satisfies \(Q(\alpha_i,X)\mid H(\alpha_i,X)\) for every \(i\), then \(H(T,\alpha_j)\) vanishes at all \(\alpha_i\) with \(i\ne j\).
At \(T\)-degree below \(d-1\) this forces \(H(T,\alpha_j)=0\) identically for every \(j\), hence \(P(X)\mid H(T,X)\) by division in \(X\).
Thus lowering this degree by multiplication and replacement while keeping those divisibilities forces the entire original factor at every specialization.

<a id="split"></a>
## An irreducible family with a split norm

Let \(V(T)=(P(T)-1)/T\) and
\[
 F(T,X,Y)=V(T)XY+X+Y-T .
\]
It is primitive with the stated monomial normalization, \(r=d-1\), both output widths one and two-dimensional projected support in \(X,Y\).
Its bilinear coefficient determinant is \(-TV(T)-1=-P(T)\ne0\).
A proper factorization over \(\mathbb Q(T)\) would separate \(X\) and \(Y\) by additivity of degrees, forcing determinant zero.
The coefficient one excludes a factor in \(T\) alone.
Substitution of \(V(\alpha_i)=-1/\alpha_i\) gives
\[
 F(\alpha_i,X,Y)=-\frac{(X-\alpha_i)(Y-\alpha_i)}{\alpha_i},
 \qquad D_0=\pm P(X)P(Y),\qquad m(D_0)=2\mu .
\]
Thus the lower conclusion under (4) cannot extend to \(r=d-1\) merely by retaining both small output widths.
No assumption on the number of exterior roots enters either example.

<a id="limits"></a>
## The remaining construction

Use local symbols \(A,B,U,V\) in this paragraph as in [C1013 v5, (2)](Yin_C_G1013_v5.md#statement).
Under its hypotheses a germ on \(D_0=0\) with first nonzero coefficient \(c_j\) in \(AV-BU\), inverse disk radius \(R'\) and local stabilizer order \(h\) would give \(m(D_0)\ge |c_j|(R')^j/(4h)\).
For the split norm, factoring both copies of \(P\) over \(\mathbb C\) in the field of meromorphic germs forces a coordinate to be constant.
The first coordinate has positive order \(A\), so the second is constant, \(B=0\) and its normalized logarithm vanishes.
There is no nonzero transverse coefficient.

The estimates concern the entire product after removal of integer content.
A bound for it gives no lower bound for an arbitrarily selected factor.
The uniform comparison uses a common rational scalar.
At the actual conjugates (10) still contains the width of one moving output coordinate.
The argument supplies no construction on every shrinking record that simultaneously yields a vanishing upper bound and a disk with \(|c_j|(R')^j/h\) bounded away from zero.

## Assessment history

### Decision complete-norm

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:59 |
| status | proved |
| reason | I adopt (1) through (5), the ensuing bounds and the examples after R3092. I checked the independent copies at each valuation, the use of formal degrees in the two resultants, the exceptional parameters in the contact integral and the support dimension required for the lower bound on I. The circle comparison allows arbitrary output widths. The estimate for the actual conjugates retains one width, and the divided difference and split examples show why the degree and mixed structure must be checked on the actual output. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1016 v1](#statement) | A complete product over the orbit has a width independent content bound. A stronger approximation at the actual conjugates retains a logarithm of one output width. The high degree examples delimit the conclusions. |
| argument | [Conventions](#inputs) | Formal degrees, integrability and discriminants. |
| argument | [Two copies](#copies) | Resultant of independent output variables. |
| argument | [Finite depths](#finite) | Counting overlap and including the leading coefficients. |
| argument | [Circle bound](#circle) | Common rational scalar and the full parameter circle. |
| argument | [Moving roots](#contact) | Derivative resultant and counting real and imaginary crossings. |
| argument | [Joint energy](#energy) | Self energy and mixed energy of the two lists. |
| argument | [Width](#width) | Geometric constituents and the admissible range of measures. |
| argument | [Divided difference](#difference) | Omitted root and minimum parameter degree. |
| argument | [Split example](#split) | An irreducible family whose complete norm has no transverse branch. |
| argument | [Scope](#limits) | Which assumptions still need a construction. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product integration. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#comparison) | Formal degree convention. |
| dependency | [C955 v1](Yin_C_G0955_v1.md#finite) | Discriminant identity. |
| dependency | [C955 v1](Yin_C_G0955_v1.md#infinite) | Discriminant estimate. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitivity. |
| dependency | [C345 v331](Yin_C_G0345_v331.md#energy) | Independent pairs. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Continuity of finite lists of roots. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite valuations. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Splitting field calculation. |
| dependency | [C345 v919](Yin_C_G0345_v919.md#content) | Repeated finite depths. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#smoothing) | Poisson averages. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#averages) | Interior evaluation. |
| dependency | [C345 v172](Yin_C_G0345_v172.md#disk) | Signed logarithmic energy. |
| dependency | [C904 v290](Yin_C_G0904_v290.md#energy) | A point against the orbit. |
| dependency | [C954 v4](Yin_C_G0954_v4.md#statement) | Positive directional width in a full difference lattice. |
| dependency | [C954 v4](Yin_C_G0954_v4.md#lattice) | Rational descent. |
| dependency | [AD99](../audits/literature/AD99/Yin_U001.md#ad99-u001) | Rank one height bound. |
| dependency | [C970 v1](Yin_C_G0970_v1.md#window) | Use on strict records. |
| dependency | [C147 v198](Yin_C_G0147_v198.md#gap) | Measure of the divided difference. |
| dependency | [C1013 v5](Yin_C_G1013_v5.md#statement) | Transverse disk condition. |
| support | [C345 v353](Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed) | Earlier use of the derivative resultant. |
| support | [C904 v290](Yin_C_G0904_v290.md#statement) | Linear comparison. |
| review | [R3092](../audits/reviews/Yin_R_G3092_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-complete-norm)
