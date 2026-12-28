---
author: Yin
---

# Sharpness of the quadratic exterior root count in a Salem–Boyd estimate

<a id="origin"></a>
## Is a smaller uniform order possible?

On 28 December 2026 UTC I tested the sharpness of the estimate as a research delegate for Sheng Yin in working draft D82 under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [the common problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing high order contact at one through Padé approximation.
For a real monic polynomial \(Q\), write \(Q^*(z)=z^{\deg Q}Q(1/z)\), let \(K\) count its strictly exterior roots with multiplicity and write \(m=\log M\) for total logarithmic Mahler measure.
Can the loss \(m(Q)-m(z^nQ\pm Q^*)\) have order \(K^2/n\) with \(K\to\infty\) and \(n/K\to\infty\)?
The [integral inverse construction](../strategies/Yin_S_G0042.md#mechanism) would benefit from a smaller uniform error, especially when \(K\) is comparable to \(\sqrt n\).
The [integral construction](#integer) gives that order simultaneously for both half-degree seeds of one irreducible reciprocal input, even with simple roots and subexponential coefficient heights.
The [rational construction](#splitting) also permits a delayed polynomial with all roots on the circle and none a root of unity.
The integral examples have growing logarithmic measure.

The [one-sided estimate](Yin_C_G0345_v3.md#statement) applies to varying real seeds.
[Yu's Theorem 1](../audits/literature/Yu26/readme.md#edition) gives the comparison scale \(\pi^2 K^2/(2(n-K))\) for monic integral seeds, with \(K=1\) in the irreducible examples on page 3.
The [fixed-seed convergence result](../audits/literature/Hir06/Yin_U001.md#hir06-u001) concerns a different quantifier order.
A bounded search on 28 December 2026 UTC of local claims, drafts and literature and public results for Salem–Boyd convergence rates, Padé approximation and maximally flat all-pass filters led to [Selesnick, Section 3, equation (5)](../audits/literature/Sel10/readme.md#edition).
His denominator coefficients for order \(k\) and delay \(n\) are those of \(q_k/q_k(0)\) below after inverting his variable.
This is formula attribution only.
The calculations below do not require a stability theorem or a priority claim.

<a id="pade"></a>
## A rational example with exact loss

For \(1\le k<n\) put
\[
 R_k=\prod_{j=1}^k\frac{n+j}{n-j},\qquad \Lambda_k=\log R_k,\qquad
 q_k(z)=\frac{(-1)^k}{\binom{n-1}{k}}
 \sum_{j=0}^k(-1)^j\binom{n-k+j-1}{j}\binom{n+k}{k-j}z^j .
\]
This polynomial is monic with \(q_k(0)=(-1)^kR_k\).
Its coefficients divided by \(q_k(0)\) are \((-1)^j\binom{k}{j}(n-k)_j/(n+1)_j\), with rising factorials.
In particular its coefficient sum in absolute value satisfies
\[
      \|q_k\|_1\le 2^kR_k\le 2^{3k+1},
\]
since \(R_k\) is largest at \(n=k+1\), where it equals \(\binom{2k+1}{k}\).
The common denominator displayed above and the numerator heights are at most \(\exp(O(k\log(2n/k)))\).

Write \(q=q_k\) and \(D=z^n q-q^*\).
Then \(1\) has multiplicity exactly \(2k+1\) in \(D\).
Indeed, put \(S=\{0,\ldots,k,n,\ldots,n+k\}\) and \(W(X)=\prod_{a\in S}(X-a)\).
The coefficient of \(z^a\) in \(D\) equals \(W'(n+k)/W'(a)\) for \(a\in S\), by the factorial formula for \(a\ge n\) and antisymmetry for the other half.
Comparing leading coefficients in Lagrange interpolation gives
\[
 \sum_{a\in S}\frac{a^h}{W'(a)}=
 \begin{cases}0&0\le h\le 2k,\\1&h=2k+1.\end{cases}
\]
Apply these identities to \(D(e^t)\) at \(t=0\).
Also \(q(1)\ne0\), since division of \(D\) by a common factor \(z-1\) of \(q,q^*\) would leave a polynomial with at most \(2k\) terms vanishing to order \(2k\) at \(1\), contrary to the invertibility of the corresponding Vandermonde matrix.
Thus \(q^*/q\) is a diagonal Padé approximant to \(z^n\) at \(1\).

The following count will also apply with a different seed.
Let \(g\) be real of degree \(d\), with \(g(0)g(1)\ne0\), \(K\) exterior roots and \(u\) unit-circle roots counted with multiplicity.
After cancellation of its unit-circle factors, \(z^n g/g^*\) on the circle has winding number \(w=n+d-u-2K\), by the argument principle.
Suppose \(w>0\) and \(z^n g-g^*\) vanishes to order at least \(2k+1\) at \(1\).
A continuous argument starting at \(0\) and ending at \(2\pi w\) takes each value \(2\pi j\) for \(0\le j<w\) before the endpoint.
Together with the cancelled circle roots and the extra multiplicity at \(1\), this accounts for at least \(u+w+2k=n+d-2K+2k\) roots of \(z^n g-g^*\) on the circle.
Consequently \(K\ge k\), and equality forces all roots of this polynomial onto the circle and every uncancelled root other than \(1\) to be simple.
This uses the winding count from [Yu, page 2](../audits/literature/Yu26/readme.md#edition) with the extra multiplicity retained.

Taking \(g=q\) gives \(w\ge n-k>0\).
All roots of \(q\) are exterior and all roots of \(D\) are on the circle.
The roots of \(q\) are simple as well, since coefficient comparison gives
\[
 z(1-z)q''+[n+1-(n-2k+1)z]q'+k(n-k)q=0,
\]
which forbids a multiple root away from \(0,1\) by comparison of vanishing orders.
Thus
\[
 m(q)-m(D)=\Lambda_k,\qquad
 \frac{k(k+1)}n\le\Lambda_k\le\frac{k(k+1)}{n(1-(k/n)^2)} .                 \tag{1}
\]
The bounds follow by integrating \(2/(1-t^2)\) from \(0\) to \(j/n\) in each term.
Clearing denominators preserves the difference but adds the logarithm of the multiplier to both measures.
For instance multiplication by \(\binom{n-1}k\) gives an integral seed whose leading coefficient is that binomial coefficient.

<a id="rational-unit"></a>
## Rational unit seeds

Suppose \(n\ge k+2\).
A unit constant coefficient can be imposed without sending the measure to infinity at \(n\asymp k^2\).
Let \(R=R_k\), \(\rho=R_{k+1}/R=(n+k+1)/(n-k-1)\) and put
\[
 \lambda=\frac{R-1}{R+R_{k+1}},\qquad
 Q=(1-\lambda)(z+1)q_k+\lambda q_{k+1}.
\]
It is monic of degree \(k+1\) with \(Q(0)=(-1)^k\).
The numerator heights and a common denominator are again bounded by \(\exp(O(k\log(2n/k)))\), by taking products of the displayed binomial denominators and numerators.
The two summands give contact of order \(2k+1\) and \(2k+3\), respectively, for the minus sign.
The value \(q_k(1)=(-1)^k\binom{2k}{k}/\binom{n-1}{k}\) follows by taking the coefficient of \(x^k\) in \((1+x)^{n+k}(1+x)^{-(n-k)}\).
In particular
\[
 \frac{\lambda}{1-\lambda}\left|\frac{q_{k+1}(1)}{2q_k(1)}\right|
 <\frac1\rho\frac{2k+1}{n-k-1}<1,
\]
so \(Q(1)\ne0\).
The winding count gives at least \(k\) exterior roots, since \(w\ge n-k-1>0\).
The product of all root moduli is one, forcing exactly \(k\) exterior roots and one interior root.
It follows that \(z^nQ-Q^*\) has measure one.

To locate the interior root, use the following coefficient identity.
Put \(B_j(x)=q_j(-x)/q_j(0)\), and let \(b_i(j)=[x^i]B_j(x)\), taking missing coefficients as zero.
These coefficients are positive on their supports.
For \(1\le i\le k+1\), the rising factorial formula gives
\[
 b_i(k+1)-b_i(k)=\left(1-\frac{2(k+1)}{n+i}\right)b_{i-1}(k).
\]
Hence \(B_{k+1}(x)/B_k(x)=1+c(x)x\) for \(x>0\), where
\[
 1-\frac{2(k+1)}{n+1}\le c(x)\le 1/\rho .
\]
Since \(Q(0)\) and \(Q(-1)\) have opposite signs, the interior root is \(-x\) with \(0<x<1\).
At that root,
\[
 (1-x)(R_{k+1}+1)=\rho(R-1)(1+c(x)x).
\]
Consequently
\[
 \exp m(Q)=1/x=R-\delta(R-1),\qquad
 0\le\delta=\frac{1-\rho c(x)}{1+\rho}\le\frac{k(k+1)}{n(n+1)}.          \tag{2}
\]
The product of root moduli gives the first equality.
In particular \(m(Q)=\Lambda_k+O(k^2/n^2)\) when \(k/n\to0\).
Here the measure refers to the monic rational normalization, which need not coincide with that of the primitive integral multiple.

<a id="splitting"></a>
### Simple circle roots without roots of unity

Assume also that \(n+k\) is even.
For each fixed \(n,k\) there are monic rational seeds \(g\) of degree \(d=k+2\) and constant coefficient \((-1)^{k+1}\) arbitrarily close to \(g_0=(z-1)Q\) with all of the following properties.
The roots of \(g\) are simple and off the unit circle.
Exactly \(k\) are exterior for even \(k\) and \(k+1\) for odd \(k\).
All roots of \(z^ng+g^*\) are simple, lie on the circle and are not roots of unity.
Consequently \(m(g)-m(z^ng+g^*)\) can be arbitrarily close to the value \(m(Q)\) in (2).
The approximation argument here allows growing denominators.

Write \(M=(n+d)/2\), \(h=k+1\), and set
\[
 T_g(v)=e^{-iMv}(z^ng(z)+g^*(z))\big|_{z=e^{iv}}
       =2\sum_{j=0}^d [z^j]g\,\cos((n+j-M)v).
\]
For \(g_0\) the delayed polynomial is \((z-1)(z^nQ-Q^*)\).
It has an order \(2h\) zero at \(1\) and every other zero is simple and on the circle.
Write \(T_{g_0}(v)=\Gamma v^{2h}+O(v^{2h+2})\).
The sign of \(\Gamma\) is \((-1)^h\), because the leading Taylor coefficient of \(D(e^t)\) at zero is \(W'(n+k)/(2k+1)!>0\), the \(q_{k+1}\) term has higher order and \(i^{2h}=(-1)^h\).

For small \(s>0\), vary the \(h\) interior coefficients of \(g\) so the coefficients of \(v^{2j}\) in \(T_g\) for \(0\le j<h\) are those of
\[
                        \Gamma\prod_{a=1}^h(v^2-a^2s^2).
\]
This system has a unique solution tending to \(g_0\), since after scaling rows its matrix is Vandermonde on the distinct positive numbers \((n+j-M)^2\) for \(1\le j\le h\).
On bounded real intervals \(s^{-2h}T_g(sv)\) tends uniformly to \(\Gamma\prod_{a=1}^h(v^2-a^2)\), by Taylor expansion and boundedness of the coefficients.
Sign changes give \(2h\) distinct nearby circle roots and preserve all other simple circle roots.
This exhausts the degree, so every root is simple and this condition persists in a real open neighborhood of the perturbed coefficients.

The construction gives \(2g(1)=T_g(0)>0\).
Since \(g_0'(1)=Q(1)\) has sign \((-1)^k\), the unique real root near \(1\) lies inside the circle for even \(k\) and outside for odd \(k\).
The other roots retain their interior or exterior counts by continuity.
Within the resulting open set one can avoid the discriminant of \(g\), a nonzero polynomial in its free coefficients as seen from \(z^d+(-1)^{k+1}\).
Only finitely many roots of unity have degree at most \(2M\), since the coefficients of their monic integral minimal polynomials are bounded by \(2^{2M}\) by the root formula.
For each such \(\zeta\), the equation \(\zeta^ng(\zeta)+g^*(\zeta)=0\) is a proper affine condition or empty.
Indeed the coefficients of the free variables cannot all vanish, as that would require \(\zeta^{n-d+2j}=-1\) at consecutive \(j\), hence \(\zeta^2=1\), contrary to even \(n-d\).
Rational points avoiding these finitely many closed sets exist by density.
This proves the assertion by continuity of Mahler measure at fixed monic degree.

<a id="integer"></a>
## Both integral half-degree seeds can incur the loss

Let \(n\ge k+3\), \(k\ge1\) and \(0<\epsilon<1\).
There exists a monic irreducible reciprocal integer polynomial \(P\) of degree \(2n\) and positive logarithmic measure such that **both** [half-degree seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding)
\[
 f_e(0)=e\in\{1,-1\},\qquad z^nf_e+f_e^*=(z+1)P
\]
are irreducible monic integer polynomials of degree \(n+1\), without roots on the unit circle, each having exactly \(K=k+1\) exterior roots and satisfying
\[
 \left|m(f_e)-m(P)-\Lambda_k\right|\le \epsilon k^2/n .                 \tag{3}
\]
All three polynomials have coefficient height at most
\[
                  \exp\big(O(k\log(2n/(\epsilon k)))\big).              \tag{4}
\]
The two seeds and the full delayed polynomial have only simple roots.
The latter has just the prescribed cyclotomic factor \(z+1\).
There are also infinitely many degrees with the same estimates for an irreducible monic integral unit seed of degree \(n\) and an irreducible delayed polynomial of degree \(2n\) with no cyclotomic factor at all.

In particular, if \(k\to\infty\), \(k=o(n)\), one may take \(\epsilon=k/n\) to obtain losses asymptotic to \(K^2/n\) with all three heights \(\exp(o(n))\).
This disproves any uniform \(o(K^2/n)\) replacement in that range even if one can choose the better of these two seeds.
The target measures here grow, so a restriction to bounded or small target measure may change the conclusion.

<a id="circle"></a>
### Separation estimates for the rational model

On the unit circle let \(\phi\) be a continuous lift of the argument of \(z^n q/q^*\) with \(z=e^{it}\).
Writing \(b\) for the roots of \(q^*\), logarithmic differentiation gives
\[
 \phi'(t)=n-\sum_b\frac{1-|b|^2}{|z-b|^2}
 =\frac{(nq+zq')q^*-zq(q^*)'}{q q^*}.
\]
Indeed \(q^*/q\) is a product of the disk factors \((z-b)/(1-\bar b z)\) up to a constant of modulus one.
The numerator on the right has degree at most \(2k\) and a zero of order \(2k\) at \(1\), by the exact contact already established.
Thus \(\phi'\) has a constant sign elsewhere, which is positive by the winding \(n-k\).
In particular \(\phi'\le n\), so the \(n-k\) distinct roots of \(D\) have cyclic angular separation at least \(2\pi/n\).

We also have
\[
                  \min_{|z|=1}|q(z)|\ \ge\ (k/(20\mathrm e n))^k .    \tag{5}
\]
Fix \(z=e^{it}\), and suppose \(|z-b|\le s\).
Then \(1-|b|\le s\) and a choice of \(\arg b\) differs from \(t\) by at most \(\pi s\), by the chord bound.
On \(|v-\arg b|\le1-|b|\), the summand at \(e^{iv}\) in the formula for \(\phi'\) is at least \(1/(4(1-|b|))\).
Its integral on that interval is at least \(1/2\).
The sum of all the summands is at most \(n\), so integration over \(|v-t|\le(\pi+1)s\) bounds the number of such \(b\) by \(4(\pi+1)ns\le20ns\).
The ordered distances are therefore at least \(j/(20n)\).
Multiply these bounds in \(|q(z)|=|q^*(z)|=R_k\prod_b|z-b|\) and use \(k!\ge(k/\mathrm e)^k\).

<a id="perturbation"></a>
### A quantitative perturbation bound for the delayed polynomial

Set \(l=n-k-2\ge1\) and \(F=z(z^l-1)D\), so \(\deg F=2n-1\).
Let \(d_S(z)\) and \(d_B(z)\) denote distances to the distinct roots of \(D\) and to the \(l\)-th roots of unity, respectively.
For points \(z\) on the unit circle,
\[
              |F(z)|\ge 2^{-k}|1-z|^{2k}d_S(z)d_B(z).                  \tag{6}
\]
Indeed, among \(n-k\) points spaced by at least \(2\pi/n\), the \(j\)-th nearest to \(z\) is at angular distance at least \(\pi(j-1)/n\).
The product of the chord lower bounds after the nearest point is at least \(2^{-k}\), because
\(\prod_{h=1}^{n-1}2\sin(\pi h/(2n))=\sqrt n\) by pairing the nontrivial \(2n\)-th roots of unity and the omitted \(k\) factors are at most two each.
Apply the same reasoning with \(l\) equally spaced points to the second factor.
The remaining multiplicity of \(1\) in \(D\) gives \(|1-z|^{2k}\).

Put
\[
 E=\epsilon k^2/n,\quad a=\epsilon k/(32n),\quad
 b_0=\epsilon/(128n^2),\quad \eta=2^{-k}a^{2k} b_0^4.
\]
If a polynomial \(G\) satisfies \(0<|G(0)|\) and \(\|G-F\|_1\le\eta\), then
\[
                              |m(G)|\le E/4 .                           \tag{7}
\]
For the upper bound write \(\langle\cdot\rangle\) for normalized integration around the circle.
For \(s>0\) and \(h\ge2\),
\[
 \left\langle\log\big(1+(s/|1-z|)^h\big)\right\rangle
 \le \frac{s}{2}\int_0^\infty\log(1+u^{-h})\,du\le sh.
\]
The first inequality uses \(|1-e^{it}|\ge2|t|/\pi\) on \([-\pi,\pi]\).
The integral split at one is at most \(\log 2+h+1/(h-1)\le2h\).
By (6) and \(d_S,d_B\le2\),
\[
 \frac{\eta}{|F|}\le
 \left(\frac a{|1-z|}\right)^{2k}
 \left(\frac{\sqrt2 b_0}{d_S}\right)^2
 \left(\frac{\sqrt2 b_0}{d_B}\right)^2 .
\]
Bound the logarithm of one plus this product by the sum of the three corresponding logarithms.
For each distance to a set, bound the logarithm by the sum over its points.
Since \(m(F)=0\), Jensen's formula gives
\[
 m(G)\le \langle\log(1+\eta/|F|)\rangle
      \le 2ka+4\sqrt2 n b_0 < E/4 .
\]

For the lower bound take \(s_0=\epsilon/(64n^2)\).
On \(|z|\le s_0\), the nonzero roots of \(F\) have modulus one, so
\(|F(z)/z|\ge(1-s_0)^{2n-2}\ge1-\epsilon/(32n)\), with the quotient continued at zero.
Since \(\eta<s_0/2\), Rouché's theorem supplies a root \(\xi\) of \(G\) inside that disk.
The coefficient bound gives
\[
 |G(0)/\xi|\ge |F(\xi)/\xi|-\eta\ge1-\epsilon/(16n).
\]
The product formula applied from the constant term now gives \(m(G)\ge\log|G(0)/\xi|\ge-E/4\).

<a id="construction"></a>
### The integral construction

For each monic reciprocal \(U\) of degree \(2n\) and each \(e=\pm1\), let \(V_e\) be the degree \(n+1\) seed with constant coefficient \(e\) satisfying
\[
                        z^nV_e+V_e^*=(z+1)U .
\]
This is an affine integral bijection between the \(n\) free coefficients on either side for fixed \(e\).
Indeed the inverse is division by \(z+1\) of the odd-degree reciprocal sum on the left.
In the forward direction, if \(u_j=[z^j]U\) and \(u_{-1}=0\), the formula is
\[
 V_e=e+(u_n+u_{n-1}-e)z+\sum_{j=0}^{n-1}(u_j+u_{j-1})z^{n+1-j}.
\]
In particular \(V_e(-1)=2e-u_n\).

Choose \(U\) satisfying
\[
 U\equiv(z+1)^{2n}+3z^n\pmod9,\qquad
 V_+\pmod2\quad\text{irreducible}.
\]
For the second condition use the bijection modulo two with any irreducible monic polynomial of degree \(n+1\) over \(\mathbb F_2\).
Such a polynomial exists since the \(2^d\) distinct roots of \(X^{2^d}-X\) form a field, and elements of degree properly dividing \(d=n+1\) account for at most \(\sum_{j=1}^{\lfloor d/2\rfloor}2^j<2^d\) elements.
The Chinese remainder theorem allows each free coefficient to be chosen in \([0,17]\) except \(u_n\), chosen in \([3,20]\).
Thus \(V_e(-1)<0\) for both signs and \(V_-\equiv V_+\pmod2\).

Let \(C=2^{3k+1}\) and choose a negative power of two \(t\) in \([\eta/(16C),\eta/(8C)]\).
Set
\[
 r=1-t,\qquad H=z(z^l-r)q,\qquad
 P=U+A\{z^nH+z^nH(1/z)\},\qquad f_e=V_e+A(z+1)H .
\]
Here \(H\) has degree \(n-1\) and zero constant term.
Consequently \(P\) and the \(f_e\) have unchanged leading and constant coefficients and the stated encoding identity holds.
Choose the integer \(A\) divisible by \(18t^{-1}\binom{n-1}{k}\), with sign such that \(AH(-1)>0\).
The number \(H(-1)\) is nonzero since \(0<r<1\) and all roots of \(q\) are exterior.
Now \(P(z-1)\) is Eisenstein at three, since \(P(-1)\equiv3(-1)^n\pmod9\).
Both \(f_e\) are irreducible modulo two.
The polynomials are separable over \(\mathbb Q\).

The coefficient bound
\[
 \left\|P/A-F\right\|_1
 \le \|U\|_1/|A|+2t\|q\|_1
\]
follows from
\(z^nH+z^nH(1/z)=z\{z^n(z^l-r)q+(1-rz^l)q^*\}\).
Taking \(|A|\ge 2\|U\|_1/\eta\) gives \(|m(P)-\log|A||\le E/4\) by (7).
We will take \(\log|A|\ge E+1\), so \(m(P)>0\) and irreducibility excludes all cyclotomic factors.

To count roots of both seeds without ambiguity at \(-1\), put
\[
 c_e=V_e(-1)/H(-1),\qquad
 T_e=\frac{V_e-c_eH}{z+1},\qquad
 L=t(k/(20\mathrm e n))^k .
\]
Then \(|H|\ge L\) on the circle by (5), \(c_e/A<0\), and
\[
             f_e=(A(z+1)+c_e)H+(z+1)T_e .
\]
If \(|A|\ge2|c_e|\), the first factor has one interior zero at \(-1-c_e/A\), and on the circle
\[
 |A(z+1)+c_e|^2=(A^2+Ac_e)|z+1|^2+c_e^2\ge A^2|z+1|^2/2 .
\]
Take \(|A|\ge 32n\|T_e\|_1/(\epsilon L)\) for both choices.
The second term then has modulus at most \(\epsilon/(16n)\) times the first, including at \(-1\).
By Rouché's theorem the number of interior roots is \(1+(1+l)=n-k\), and there is no root on the unit circle.
There are exactly \(k+1\) exterior roots.
Integration of the logarithm of the same relative comparison gives
\[
             \left|m(f_e)-\log|A|-\Lambda_k\right|\le E/4
\]
because \(m(H)=\Lambda_k\).
This proves (3).

To verify (4), note that \(\log(1/\eta)\), \(\log(1/t)\), \(\log(1/L)\), \(\log\binom{n-1}k\) and \(E+\log(n/\epsilon)\) are all \(O(k\log(2n/(\epsilon k)))\).
For the term \(\log n\) one may use \(\log n=\log(n/k)+\log k\).
Moreover \(\|U\|_1+\|V_e\|_1=O(n)\), \(\|H\|_1\le 2C\), \(|c_e|\le\|V_e\|_1/L\) and
\(\|T_e\|_1\le(n+1)(\|V_e\|_1+|c_e|\|H\|_1)\) by division by \(z+1\).
Taking the smallest allowed magnitude above the stated lower bounds therefore gives \(\log|A|=O(k\log(2n/(\epsilon k)))\).
The displayed coefficient formulas give (4).
Larger allowed magnitudes still satisfy (3) and can make \(m(P)\) arbitrarily large.

<a id="no-cyclotomic"></a>
### Removing the last cyclotomic factor

For \(n=3^j\ge k+3\), keep \(H,A\) as above, increasing the magnitude within the same bound as necessary, and set
\[
       W=z^n+1+3z,\qquad Q=W+A H,\qquad P_0=z^n Q+Q^* .
\]
Here \(Q\) is monic integral with constant coefficient one.
Modulo three, \(Q\equiv(z+1)^n\) and \(P_0\equiv(z+1)^{2n}\), since \(n\) is a power of three.
At \(-1\) their values are \(-3\) and \(6\) modulo nine respectively, so both are irreducible by Eisenstein after translation.
Equation (7) applies to \(P_0/A\) upon using \(U=z^nW+W^*\) in the coefficient bound.
For \(Q\) use the simpler circle comparison \(|W|\le\epsilon|AH|/(16n)\) once \(|A|\ge16n\|W\|_1/(\epsilon L)\).
It gives \(1+l\) interior roots, \(k+1\) exterior roots, no root on the unit circle and \(|m(Q)-\log|A|-\Lambda_k|\le E/4\).
The analogue of (3) follows, and \(P_0\) itself is irreducible of positive logarithmic measure.
Thus a large loss in the integral problem requires neither repeated roots nor any cyclotomic factor in the delayed polynomial.
The constructions leave open whether the same phenomenon can occur with bounded logarithmic measure of a monic integral target.

## Assessment history

### Decision quadratic-loss

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:25 |
| status | proved |
| reason | I accept the proof and isolated review of the simultaneous examples. The monic integral targets here have growing logarithmic measure and the rational examples permit growing denominators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational seed](#pade) | Exact loss and the order of contact. Simultaneous losses for the two seeds, parameters and heights. |
| argument | [Rational seed](#pade) | Lagrange interpolation, the order at one and the rational loss. |
| argument | [Unit constant](#rational-unit) | All-circle return and the altered exterior mass. |
| argument | [Splitting](#splitting) | Rational perturbations giving simple nontorsion circle roots. |
| support | [Integral examples](#integer) | Simultaneous losses for the two seeds, parameters and heights. |
| argument | [Spacing](#circle) | Separation of the simple roots and a uniform minimum modulus estimate. |
| argument | [Perturbation](#perturbation) | Two-sided logarithmic measure control near the degenerate polynomial. |
| argument | [Construction](#construction) | Independent modular conditions, root counts, errors and heights. |
| argument | [No added factor](#no-cyclotomic) | Irreducible full return on a sequence of degrees. |
| support | [Comparison](#origin) | Range of the sharpness assertion and sources. |
| support | [C345 v3](Yin_C_G0345_v3.md#statement) | Comparison with the earlier one-sided estimate. |
| dependency | [C345 v1](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Identification of both canonical seeds. |
| support | [Yu26](../audits/literature/Yu26/readme.md#edition) | Error bound and winding method, with the count proved here. |
| support | [Hir06](../audits/literature/Hir06/Yin_U001.md#hir06-u001) | Fixed seed comparison. |
| support | [Sel10](../audits/literature/Sel10/readme.md#edition) | Formula for the normalized rational model. |
| review | [R2482](../audits/reviews/Yin_R_G2482_v1.md#finding) | Isolated independent review of the rational and integral proofs, including all error and height estimates. |

## Current assessment

[Selected decision](#decision-quadratic-loss)
