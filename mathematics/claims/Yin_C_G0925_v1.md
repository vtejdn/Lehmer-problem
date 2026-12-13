---
author: Yin
---

# Finite pole costs and the planar area of Frobenius logarithmic derivatives

<a id="test"></a>
## A fourth differential and its two costs

**Definition.**
Let \(U\in\mathbb Q[z]\) be monic irreducible reciprocal with constant term one and no torsion root, and let \(P=UT\) with \(T\) any monic cyclotomic product.
Write \(m\) for total logarithmic Mahler measure at infinity and \(\nu,dA\) for probability measure on the circle and normalized area on the open unit disk \(\mathbb D\), respectively.
Let \(\mathcal P\) be any finite nonempty prime set, possibly varying with the input.
For each \(p\) allow an independent quotient \(K_p\) of two monic cyclotomic products.
Put \(R=PK_p\) when discussing that prime and define
\[
 \mathcal L R(z)=zR'(z)/R(z),\quad
 F_p(R;z)=\mathcal L R(z)-(\mathcal L R)(z^p)
       =\frac{z}{p}\frac{d}{dz}\log\frac{R(z)^p}{R(z^p)},\qquad
 \omega_p=F_p(R;z)^2(dz)^{\otimes4}.
\]
The logarithmic derivative is taken rationally.
The coefficient has poles of order two at the simple poles of \(F_p\); the fourth differential's fractional area is
\[
             A_p(R)=\int_{\mathbb D}|F_p(R;z)^2|^{2/4}\,dA(z)
                    =\int_{\mathbb D}|F_p(R;z)|\,dA(z).
\]
This exponent is chosen to measure the first absolute power of a logarithmic derivative, not a smaller power of that derivative.

Over a finite place \(\ell\), normalize \(|\ell|_\ell=1/\ell\) and count poles of the coefficient of \(\omega_p\) over an algebraic closure with multiplicity.
Consider the following [finite-prime and area test](../strategies/Yin_S_G0011.md#staged-roadmap):
\[
 \begin{split}
  J_{\ell,p}(R)&=\tfrac14\sum_{b\text{ pole in }|z|_\ell<1}\log(1/|b|_\ell),\\
  \mathcal I_{\mathcal P}(P)&=\inf_{(K_p)}\frac1{|\mathcal P|}
        \sum_{p\in\mathcal P}\left(A_p(PK_p)+\sum_\ell J_{\ell,p}(PK_p)\right).
 \end{split}                                                         \tag{1}
\]
We prove the following properties.

* The finite contribution for each \(p\) is the logarithm of the least positive common denominator of the coefficients of \(U\), independently of the corrections.
* The entire test is unchanged by \(T\).
* For the irreducible Salem family below, \(\mathcal I_{\mathcal P}\) stays between two absolute positive constants for all prime sets, while the logarithmic resultant at each prime divided by the degree stays between \(\log p\) and \(\log 8+p\log4\).
* For integral \(U\) with \(m(U)\) bounded, uniform boundedness of (1) is equivalent to uniform boundedness of \(\|\log|U|\|_1\), and hence to each of the [five window bounds](Yin_C_G0147_v200.md#window).

In particular (1) does not by itself establish an upper bound on the test for the full set of irreducible inputs on one positive window.

<a id="finite"></a>
## The denominator and the removable torsion

For each \(p\), the roots of \(U\) and \(U(z^p)\) are simple, nontorsion and disjoint: a root and its \(p\)-th power cannot be conjugate, since iteration of the corresponding Galois automorphism would make the root torsion.
At a root \(a\) of \(U\) the residue of \(F_p\) is \(a\); at a root \(b\) of \(U(z^p)\) it is \(-b/p\).
All further possible poles from the corrections or \(T\) are torsion, so they have absolute value one at every place.
No irreducibility of \(U(z^p)\) is needed: the formula includes the whole pullback because it is a logarithmic derivative of the whole polynomial.

Each root inside the finite-place disk contributes once from \(U\) and the same total from its \(p\) preimages, before multiplying orders by two.
Hence
\[
             J_{\ell,p}(R)=\sum_{U(a)=0}\log^+|a|_\ell^{-1}
                          =\log\max_j|[z^j]U|_\ell .                 \tag{2}
\]
For the second equality factor with constant term one and use multiplicativity of the maximum coefficient norm: after scaling each factor to norm one its reduction is nonzero and the product of those reductions stays nonzero.
This gives the first assertion by summation.
At infinity the analogous pole sum with the same factor \(1/4\) is \(m(U)\), by the constant term.

If (2) vanishes, \(R\) and its inverse are integral formal series over \(\mathbb Z_{(\ell)}\), since the cyclotomic factors have constant terms \(\pm1\).
Then \(F_p\) has integral coefficients there and \(\omega_p\) is \((1-z)^4F_p^2\) times \((d\log(1-z))^{\otimes4}\) in the formal module over \(\mathbb Z_{(\ell)}[[z]]\).
If (2) is positive, the coefficient of \(\omega_p\) has a pole in the open \(\ell\)-adic disk and cannot have an integral Taylor series: that series would converge at the pole, contradicting the identity after clearing its reduced denominator.
In particular the [rational pseudo-Salem inputs](Yin_C_G0910_v6.md#range) with genuine denominator prime \(q\) pay at least \(\log q\) even if \(q\notin\mathcal P\).
For the [reducible integer controls](Yin_C_G0147_v125.md#tests), multiplication by \(T\) permutes the allowed quotients at each prime, so their full test is exactly the test of the fixed minimum alone.
This cancellation concerns the optimized quantity, not the uncorrected area.

<a id="salem"></a>
## An unbounded-degree integral control

For odd \(n\ge3\) take
\[
                     U_n=z^n(z-3)+1-3z,\qquad d=n+1.
\]
The function \(z^n(z-3)/(1-3z)\) has modulus one on the circle and winding number \(n-1\), so there are at least \(n-1\) distinct circle roots by the [winding argument for a Pisot return](Yin_C_G0147_v140.md#roots).
The signs at three and four give a root \(\beta\in(3,4)\), and reciprocity gives its inverse.
These account for the full degree.
If a root of unity \(\xi\) were a root, the algebraic integer \(\xi^n+\xi=(1+\xi^{n+1})/3\) would have every conjugate of modulus at most \(2/3\), hence vanish by its norm.
Then \(\xi^{n+1}=-1\) and \(\xi^2=1\), impossible for odd \(n\).
The monic minimum of \(\beta\) must contain its inverse by the unit norm; all other factors would be cyclotomic by [Kronecker's theorem](../audits/literature/MV226/Yin_U001.md#mv226-u001).
Thus \(U_n\) is a Salem minimum, and every positive power preserves degree since any automorphism fixing the power must send \(\beta\) to the unique conjugate of its modulus.

For every prime \(p\), the [Frobenius floor](Yin_C_G0911_v1.md#digits) and direct evaluation give
\[
             \log p\le d^{-1}\log|\operatorname{Res}(U_n,U_n(z^p))|
                       \le\log 8+p\log4 .                           \tag{3}
\]
Indeed \(|U_n(a^p)|\le8\max(1,|a|)^{pd}\) at each conjugate \(a\).
For every correction, the only pole of \(F_p\) inside \(|z|=r\) for \(3/8\le r\le7/16\) is \(\beta^{-1}\), with residue \(\beta^{-1}>1/4\), since \(\beta^{-1/p}>1/2\).
The residue formula and integration in \(r\) therefore give \(A_p(U_n K_p)\ge1/32\).

Here is a direct uniform upper bound without corrections.
Put \(B(z)=(z-3)/(1-3z)\).
On \(1/2\le |z|=r<1\) one has \(|B(z)|\le r^{-C}\) and \(|\mathcal L B(z)|\le C\) for an absolute \(C\), by bounded radial derivatives and the boundary modulus.
For \(n>2C\),
\[
   |\mathcal L U_n(z)-\mathcal L(1-3z)|
                  \le (n+C)\frac{r^{n-C}}{|1+z^n B(z)|}.
\]
The angle of \(z^nB(z)\) increases with speed between \(n-C\) and \(n+C\) on each such circle.
Writing \(s=n-C\), its modulus is between zero and \(r^s\); at angle \(t\) the denominator is at least a constant times \(1-r^s+\operatorname{dist}(t,\pi+2\pi\mathbb Z)\), by minimizing along a ray and using the modulus bound.
Thus the angular mean on the right is \(O(nr^s(1+|\log(1-r^s)|))\), by changing the angle and counting at most \(n+C+1\) turns.
Its radial integral is bounded by the substitution \(u=r^s\).
For \(|z|\le1/2\) the polynomials and first derivatives converge uniformly to \(1-3z\) and its derivative, and \(1/\beta\to1/3\) by \(\beta-3=(3\beta-1)/\beta^n\).
After removal of that linear factor the quotients converge uniformly to one on the slightly larger disk of radius \(2/3\) when the factor is \(1-\beta z\), by division on its boundary and the maximum principle.
Their derivatives are therefore uniformly bounded on the smaller disk, and the isolated simple logarithmic pole has bounded area integral.
Each of the finitely many remaining inputs also has finite integral.
This proves \(\int_{\mathbb D}|\mathcal L U_n|\,dA=O(1)\) and \(|\mathcal L U_n(z)|\ll|z|\) for \(|z|\le1/8\).
For any such function \(L\) the power substitution gives
\[
       \int_{\mathbb D}|L(z^p)|\,dA(z)=\frac1p\int_{\mathbb D}
                           |L(w)|\,|w|^{2/p-2}\,dA(w)\ll1,           \tag{4}
\]
by splitting at radius \(1/8\).
This proves the upper bound in the third test, uniformly even as the prime set grows.

<a id="trace"></a>
## From area to a corrected boundary logarithm

For any of the rational functions \(R\) above, write \(g(t)=\log|R(e^{it})|\), with circle mean \(m(U)\).
For \(v(z)=\log|R(z)|-p^{-1}\log|R(z^p)|\), the gradient has magnitude \(|F_p(R;z)|/|z|\) away from the finite divisor.
We have
\[
        \|v|_{\partial\mathbb D}-\textstyle\int_{\partial\mathbb D}v\,d\nu\|_1
                           \ll A_p(R).                              \tag{5}
\]
Indeed, for each radius \(1/2<r<3/4\) avoiding divisor moduli, radial integration at almost every angle bounds the mean absolute difference of the boundary values and the values at \(r\) by a constant times the area integral on the outer half-annulus.
The mean oscillation at that radius is bounded by the integral of the absolute angular derivative there, which is at most the integral of \(|F_p|\) in the angle.
Averaging over these radii proves (5) by the triangle inequality, also for the difference of the means.
The exceptional rays have angular measure zero and all logarithmic singularities on the boundary are integrable.

The centered boundary function in (5) is \((g-m(U))-p^{-1}(g(p\,\cdot)-m(U))\).
The reverse triangle inequality therefore gives
\[
                   (1-1/p)\|g-m(U)\|_1\ll A_p(R).                    \tag{6}
\]
If (1) is uniformly bounded we can select corrections within one of the infimum and then one prime with bounded area.
For integral \(U\) of bounded measure, (6) and [removal of signed corrections](Yin_C_G0147_v200.md#window) give the required uncorrected logarithm bound.

<a id="sparse"></a>
## Area of a short integer polynomial

For the other direction we prove that for every integer polynomial \(H\) with \(H(0)\ne0\) and sum of absolute coefficients at most \(K\),
\[
                    \int_{\mathbb D}|H'/H|\,dA\ll_K1.                \tag{7}
\]
First, for every trigonometric polynomial \(T\) with at most \(k\) frequencies and constant coefficient of modulus at least one, there are \(c_k,C_k>0\) with
\[
                     \nu\{|T|<x\}\le C_k x^{c_k}\quad(0<x<1).         \tag{8}
\]
The one-term case is immediate.
If the small-value set has measure \(b>0\), its intersection with a translate by \(u\) has mean measure \(b^2\) over \(u\).
For a nonzero frequency \(j\) of \(T\), discarding the shifts with \(|1-e^{iju}|<b/4\) loses at most \(b^2/2\) in this integral, since each intersection has measure at most \(b\) and the discarded shifts have measure at most \(b/2\).
At a remaining shift with intersection of measure at least \(b^2/2\), use
\((T(t+u)-e^{iju}T(t))/(1-e^{iju})\).
It has one fewer frequency, the same constant coefficient and modulus below \(8x/b\) on the intersection.
Induction, allowing the trivial estimate above one, gives (8) with \(c_k=c_{k-1}/(2+c_{k-1})\).
This bounds the second moment of \(\log^-|H|\) on every circle of radius at most one by integrating its exponential tail.

We also use the following local gradient estimate for a difference \(u\) of two polynomial log moduli, with \(Z\) the union of their zero lists counted with multiplicity.
For a measurable region \(E\) and its open \(t\)-neighborhood \(E_t\),
\[
            \int_E |\nabla u|\,dA
              \ll t^{-1}\int_{E_t}|u|\,dA+t\,\#(Z\cap E_t).           \tag{9}
\]
For almost every center \(z\in E\), remove the signed terms \(\log(|w-a|/t)\) for zeros in \(|w-z|<t\), leaving a harmonic function on this disk.
Its gradient at the center is bounded by a constant times \(t^{-3}\) times its absolute integral there, by the first angular Fourier coefficients on concentric circles integrated in radius.
Each removed term has absolute integral \(O(t^2)\) on the disk and gradient magnitude \(1/|z-a|\) at the center.
Integrating in \(z\), the first integral for \(u\) has overlap area at most \(t^2\) per point, while each zero costs \(O(t)\) from the integrals of \(1/t+1/|z-a|\) within distance \(t\).
This proves (9), using normalized planar area also outside the unit disk.

Induct on the number of terms in (7), with the constant case immediate.
Write \(H=Q+a z^N\) with \(N=\deg H\ge1\), and take \(u=\log|H|-\log|Q|\).
On the boundary strip \(0<1-|z|\le1/N\) apply (9) with \(t=1/(4N)\).
On the enlarged strip both absolute logarithms have angular means bounded in terms of \(K\): their positive parts are bounded by \(\log K+1\) and the means of their signed logarithms are nonnegative by their nonzero integer constant terms.
The strip has area \(O(1/N)\) and the total zero count is at most \(2N\), giving a bounded cost.

Cover the rest by shells \(s\le 1-|z|\le2s\) for \(s=2^j/N\le1\), \(j\ge0\), taking \(t=s/4\) in (9).
On each enlarged shell of area \(O(s)\), \(|H-Q|\le K e^{-3Ns/4}\).
The angular mean of \(|u|\) is \(O_K(e^{-c_K Ns})\) for some \(c_K>0\).
Indeed when both moduli are at least \(e^{-Ns/4}\) this follows by the scalar logarithm estimate, while on the complement use (8), the bounded second moments of the two log moduli and Cauchy–Schwarz.
The first terms of (9) are therefore summable uniformly in \(N\).
Each zero \(\alpha\) on an enlarged shell has \(1-|\alpha|\) between \(3s/4\) and \(9s/4\) and occurs in boundedly many enlarged shells.
The sum of its costs is \(O(1-|\alpha|)\), and the sum of these distances for both polynomials is at most \(2\log K\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) at radius one.
Thus the integral of \(|\nabla u|\) is bounded; addition of the bound for \(Q\) proves (7).

<a id="converse"></a>
## The uncorrected area at every prime

Suppose now that \(U\) is integral and \(\|\log|U|\|_1\) is uniformly bounded.
The [integer pair estimate](Yin_C_G0147_v199.md#height) applied to \((U,1)\) gives \(U=A/B\) with both lengths uniformly bounded.
Remove the common monomial, so both constant terms are nonzero since \(U(0)=1\).
By (7) applied separately, \(\int_{\mathbb D}|\mathcal L U|\,dA\) is bounded.
Also \(|\mathcal L U(z)|\ll_K|z|\) on a fixed disk about zero, since there both polynomials are bounded away from zero and have bounded derivatives by their length bound \(K\) and their nonzero integer constant terms.
Equation (4), splitting at that fixed radius, bounds \(A_p(U)\) uniformly in every prime.
Take \(K_p=1/T\) in (1), proving the last equivalence.
Thus the test passes both arithmetic controls and has bounded cost independently of degree on the displayed Salem family.
A uniform upper bound for (1) on one full positive dyadic window would imply the unrestricted gap by the [window implication](Yin_C_G0147_v200.md#window); the calculation on this family does not give that bound.

## Assessment history

### Decision fourth-differential

| Field | Value |
| --- | --- |
| date | 2026-12-12T14:13 |
| status | proved |
| reason | The two pole lists give exactly the denominator cost. The annular trace estimate, signed removal and the shell estimate give both directions of the area criterion. The resultant in (3) is not part of the finite pole sum, which vanishes for integral inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Test](#test) | All four assertions for any nonempty finite prime set and independent signed corrections. Degree-independent area bound (7) for a nonzero constant term and bounded integer coefficient length. |
| argument | [Finite places](#finite) | Full pullbacks, Gauss norms, formal integrality, denominator detection and torsion invariance. |
| argument | [Salem family](#salem) | Irreducibility, degree preservation, separate resultant estimates and two-sided area bounds. |
| argument | [Trace](#trace) | From corrected area to the uncorrected boundary estimate. |
| argument | [Short polynomials](#sparse) | Direct sublevel proof, local gradient estimate, summation by depth and induction on the number of terms. |
| argument | [Converse](#converse) | Uncorrected area bound uniform in every prime. |
| dependency | [Rational inputs](Yin_C_G0910_v6.md#range) | Genuine denominator prime in the reciprocal irreducible family. |
| dependency | [Integer controls](Yin_C_G0147_v125.md#tests) | Appended cyclotomic factors. |
| dependency | [Winding](Yin_C_G0147_v140.md#roots) | Distinct points over the direction minus one. |
| dependency | [Frobenius](Yin_C_G0911_v1.md#digits) | Resultant floor with full multiplicities. |
| dependency | [Removal](Yin_C_G0147_v200.md#window) | Equivalence of the signed and uncorrected bounds and the dyadic window implication. |
| dependency | [Integer pair](Yin_C_G0147_v199.md#height) | Short presentation for the converse. |
| dependency | [Kronecker](../audits/literature/MV226/Yin_U001.md#mv226-u001) | Exclusion of other factors of the Salem polynomial. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Logarithmic means and total depth, including boundary zeros. |
| dependency | [Sublevel estimates](../audits/literature/BS13/Yin_U001.md#bs13-u001) | Attribution for (8), a special case of Theorem 2.1; the argument here proves the needed version directly. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_G1479_v1.md#finding) | All six sections, estimates (1)–(9), the two controls and the dependency interfaces. |

## Current assessment

[Selected decision](#decision-fourth-differential)
