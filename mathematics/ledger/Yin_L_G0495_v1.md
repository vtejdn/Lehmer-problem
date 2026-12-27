---
author: Yin
---

# Testing the denominators of two consecutive interpolations

<a id="question"></a>
## Can the field index make the two rank conditions hold?

I compared two strategic proposals for Sheng Yin on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
One delegate proposed testing the determinants of two truncated moment matrices.
Another considered the invariant factors of the translated modules and the actual depths of clusters of powered conjugates.
These are exploratory deductions and tests without independent review of the arithmetic criterion.
The degree obstruction itself is the [separate comparison in C345 v1010, (5)](../claims/Yin_C_G0345_v1010.md#statement).

Let \(P\) run over [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) of degree \(d\), with total natural logarithmic Mahler measure \(\mu\), root \(\alpha\) and full degrees under every power.
Use
\[
      q=\lceil d/\mu\rceil,\qquad s\in\{q,q+1\},\qquad
      r=\lfloor\sqrt d/3\rfloor,\qquad x=\alpha^s.
\]
We have \(s\mu/d\to1\), and \(\alpha,x\) are units generating the same field.
For the conjugates \(\alpha_i\) take \(x_i=\alpha_i^s\), pairwise distinct.
Set \(P_s=\prod_i(Z-x_i)\).
The simultaneous loss of column rank below \(r\) at both exponents in the following test would contradict the cited degree comparison for large \(d\).
There is no argument yet forcing either rank loss from small measure.

<a id="rank"></a>
## The column spaces

Put \(O=\mathbb Z[\alpha]\), \(L_s=\mathbb Z[x]\), \(M_s=L_s+\alpha L_s\) and
\[
 I_s=[O:L_s],\qquad J_s=[O:M_s],\qquad A_s=M_s/L_s,
 \qquad a_s=\log|A_s|,\qquad i_s=\log I_s .
\]
Thus \(a_s=i_s-\log J_s\).
Write \(D_{s,r}\) for the product of the largest \(r\) invariant factors of \(A_s\), padding with ones.
Define
\[
 u_b=\sum_i\frac{\alpha_i x_i^b}{P_s'(x_i)},\qquad
 H_{s,r}=(u_{b+a})_{0\le b<d-r,\ 0\le a<r}.
\]
Let \(\lambda\) take the coefficient of degree \(d-1\) in the representative of an element in the power basis of \(x\).
Lagrange interpolation gives \(u_b=\lambda(\alpha x^b)\).
The kernel of \(v\mapsto(\lambda(x^b v))_{0\le b<d-r}\) over the rationals is exactly the span \(V_r\) of the powers of degree below \(r\).
These powers are killed and on the remaining powers in reverse order the matrix is triangular with diagonal one.
Thus
\[
             \operatorname{rank}H_{s,r}<r
            \quad\Longleftrightarrow\quad
                    n_{s,1}<r,
\]
where \(n_{s,1}\) is the least degree of a rational function over \(\mathbb Q\) sending \(x\) to \(\alpha\).
Indeed the rank condition says \(\alpha V_r\cap V_r\ne0\), and a nonzero polynomial of degree below \(r\) cannot vanish at \(x\).

Every maximal minor \(\Delta\) of \(H_{s,r}\) satisfies \(D_{s,r}\Delta\in\mathbb Z\).
Choose a basis of \(M_s\) in which the inclusion of \(L_s\) is diagonal in Smith form.
The \(r\) column elements belong to \(M_s\), and the row functionals are integral on \(L_s\) since \(P_s\) is monic integral.
Multilinearity and alternation bound every denominator by the product of the largest \(r\) invariant factors in the divisibility order.

<a id="criterion"></a>
## Cross differences and the proposed saving

Put \(b_i=\max(1,|x_i|)\) in this section and set
\[
 E_{s,r}=\max_{|I|=r}\sum_{i\in I,\ l\notin I}
                          \log\frac{b_i b_l}{|x_i-x_l|}.
\]
For a nonzero maximal minor the proposed estimate is
\[
 \log |D_{s,r}\Delta|\le\log D_{s,r}+E_{s,r}
                           +\mu-rs\mu+O(r^2\log(2d)).                \tag{1}
\]
To see this expand by Cauchy–Binet using the conjugate expression for \(u_b\).
For a subset \(I\) the two alternants have columns of exponents \(0,\ldots,r-1\) and a selection from \(0,\ldots,d-r-1\).
The internal pair factors in \(\prod_{i\in I}P_s'(x_i)\) cancel the first Vandermonde and the Vandermonde dividing the second alternant.
The latter quotient is integral of degree at most \(d-2r\) in each variable.
Its coefficient sum in absolute value is at most \(r!(rd+1)^{r(r-1)/2}\).
Indeed each division by a difference of two variables is exact by alternation and relative primality of the distinct factors.
Synthetic division, treating one variable as the indeterminate, costs at most the initial total degree plus one in the sum of absolute coefficients.
The cross factors in the denominator supply the product
\[
   \prod_{i\in I} b_i^{d-r}\prod_{l\notin I} b_l^r
       =\exp(rs\mu)\prod_{i\in I}b_i^{d-2r}
\]
up to a loss of at most \(\exp E_{s,r}\), since \(\sum_i\log b_i=s\mu\).
The numerator contribution \(\prod_{i\in I}|\alpha_i|\) is at most \(\exp\mu\).
The sum over \(\binom dr\) subsets gives (1).

A sufficient arithmetic construction would give on an infinite subsequence of every shrinking record sequence
\[
 \log D_{s,r}+E_{s,r}\le(1-\epsilon)rs\mu
        \qquad(s=q,q+1)                                               \tag{2}
\]
for a fixed \(\epsilon>0\) on the subsequence.
The error in (1) is \(o(rs\mu)\).
Thus (2) forces simultaneous vanishing of the maximal minors by integrality, whereas the two degrees in the [composition inequality](../claims/Yin_C_G0345_v1010.md#composition) cannot both be below \(r\).

<a id="index"></a>
## Necessary conditions even at one exponent

An average over all \(I\) gives
\[
 \frac{E_{s,r}}r\ge
 \frac{2(d-r)}{d(d-1)}
  \left((d-1)s\mu-i_s-\tfrac12\log|\operatorname{disc}P|\right).         \tag{3}
\]
Indeed each unordered pair crosses the cut with probability \(2r(d-r)/(d(d-1))\).
Use the [power order identity](../claims/Yin_C_G0231_v1.md#powered-order-index)
\(|\operatorname{disc}P_s|=I_s^2|\operatorname{disc}P|\).
The Vandermonde bound
\(\log|\operatorname{disc}P_s|\le d\log d+2(d-1)s\mu\)
follows by Hadamard on its power rows.
In particular \(0\le i_s\le (1+o(1))d^2\), and \(\log|\operatorname{disc}P|=O(d\log d)\) by the same calculation at exponent one.

The involution \(\alpha\mapsto\alpha^{-1}\) defines a field automorphism since \(P\) is reciprocal.
Composed with multiplication by \(\alpha\), it gives an additive involution of \(M_s\) exchanging \(L_s,\alpha L_s\).
Thus the two images modulo \(p M_s\) have equal dimension and span the full \(d\)-dimensional space.
This yields \(\dim_{\mathbb F_p}(A_s/pA_s)\le d/2\) for every \(p\), so \(\log D_{s,r}\ge (2r/d)a_s\).
Equations (2) and (3) at that one exponent would give \(\log J_s\ge ((1+\epsilon)/2-o(1))d^2\).

There is a stronger condition after the single rank loss.
Take a reduced jointly primitive representation \(U/V\) of degree \(n_{s,1}<r\) sending \(x\) to \(\alpha\).
Reciprocity implies \(R(Z)R(Z^{-1})=1\) for \(R=U/V\), by the degree bound \(2r<d\) and evaluation at \(x\).
The equality of products of the Laurent polynomials and their inverses under substitution shows \(U,V\) have equal contents by multiplicativity of content.
Thus \(V\) is primitive.
The cyclic \(L_s\)-module \(A_s\) generated by the class of \(\alpha\) is killed by \(V(x)\), since \(\alpha V(x)=U(x)\).
Reducing modulo \(p\), the nonzero polynomial \(\bar V\) shows the rank at every prime is at most \(\deg V<r\).
Thus \(D_{s,r}=|A_s|\).
With \(\ell=i_s/d^2\), (2) and (3) now require
\[
  \ell\ge (1+\epsilon)/2-o(1),\qquad
  a_s\le rd\big(2\ell-1-\epsilon+o(1)\big),\qquad
  \log J_s=i_s-O(rd).                                                   \tag{4}
\]
So the test would need nearly the whole index already in \(J_s\).

<a id="fibres"></a>
## More than two generators on a fibre

For a residue root \(\xi\) of \(\bar P\) at \(p\) denote its multiplicity by \(m_\xi\).
Over the algebraic closure of the residue field set
\[
     k_{p,\gamma}(s)=\sum_{\xi^s=\gamma}
                        \min\{m_\xi,p^{v_p(s)}\}.
\]
There is an exact test
\[
                  p\mid J_s\quad\Longleftrightarrow\quad
                      \max_\gamma k_{p,\gamma}(s)\ge3 .                 \tag{5}
\]
Indeed on the generalized \(\gamma\)-space for \(x\) acting on the reduction of \(O\), quotienting by \(x-\gamma\) gives the polynomial algebra modulo \(\gcd(\bar P,Z^s-\gamma)\).
Its dimension is \(k_{p,\gamma}(s)\) by the root multiplicities.
The images of \(1,\alpha\) generate this vector space exactly when its dimension is at most two.
In that case their polynomial translates by \(x\) generate the whole generalized space by nilpotence of \(x-\gamma\).
Projections onto the separate spaces are polynomials in \(x\) by the Chinese remainder theorem.
Thus they all pass the test for generation exactly when \(M_s+pO=O\), proving (5).

For any one such fibre of length \(k\) we have
\[
                 v_p(J_s)\ge\sum_{j\ge0}(k-2(j+1))_+
                              =\left\lfloor(k-1)^2/4\right\rfloor       \tag{6}
\]
when \(k\ge1\).
Here is a two-generator variant of the [successive reductions of a cyclic module](../claims/Yin_C_G0904_v57.md#lattice).
Use \(N_j=\{z\in O:p^jz\in M_s\}\).
For \(j\ge1\), multiplication by \(p^{j-1}\) injects \(N_j/N_{j-1}\) into \(N_1/M_s\).
Multiplication by \(p\) identifies the latter with the kernel of \(M_s/pM_s\to O/pO\).
All maps commute with \(x\).
Every submodule of \(M_s/pM_s\) has at most two generators over \(\mathbb F_p[X]\), since its inverse image in the free two-generator module does.
For the latter assertion project onto one coordinate, lift one generator of its image and use one generator of the kernel, both ideals being principal.
Thus the image of \(N_j\) in \(O/pO\) requires at most \(2(j+1)\) generators by induction, beginning with \(M_s\).
On the indicated scalar quotient this bounds its dimension after extending the residue field.
Its codimension in \(O/pO\) is at least the summand in (6).
Summing codimensions gives \(v_p(J_s)\), as is seen on a diagonal inclusion with elementary divisors \(p^a\), each of which contributes one for \(j<a\).

<a id="control"></a>
## A test outside the small measure limit

The second proposal supplied the following family for comparison.
Let \(s=30k+10\) with \(k\to\infty\), and take the nearest even integer \(d\) to \((s-1/2)\log300\).
Use
\[
 \begin{split}
 P(Z)={}&Z^d+1-300(Z^{d-1}+Z)+5(Z^{d-s}+Z^s)\\
        &\qquad+9(Z^{d-s-1}+Z^{s+1})+45Z^{d/2}.
 \end{split}
\]
On the unit circle divide by \(Z^{d/2}\).
The values at consecutive extrema of \(-600\cos((d/2-1)\theta)\) alternate in sign since the remaining terms have total modulus at most \(75\).
There are at least \(d-2\) distinct circle roots.
At real \(Z\ge299\), dividing instead by \(Z^{d-1}\) gives \(Z-300+O(299^{1-s})\), so there is a large positive root \(300+O(299^{1-s})\) and its reciprocal supplies the last root.

At any putative root of unity \(\zeta\), all conjugates of \(1+\zeta^{d-2}\) would have modulus at most \(75/300\).
The algebraic integer norm forces \(1+\zeta^{d-2}=0\).
The central coefficient \(45\) then exceeds the sum \(30\) of the other remaining moduli.
This is impossible.
Every monic integral factor missing the unique exterior root would have all its nonzero roots torsion by [Kronecker's criterion](../audits/literature/Smy08/Yin_U001.md#smy08-u001).
Thus \(P\) is irreducible.
All powers preserve degree since the exterior root of each power has just one preimage in the conjugate list and all the fibres have equal sizes.
We have \(\mu\to\log300\) and \(d/\mu=s-1/2+O(1)/\log300+o(1)\), with rounding error in \(d\) at most one.
Hence \(\lceil d/\mu\rceil=s\) eventually.

The reductions are
\[
 \bar P=(Z^s-1)(Z^{d-s}-1)\ \bmod 3,\qquad
 \bar P=(Z^{s+1}-1)(Z^{d-s-1}-1)\ \bmod 5.
\]
At \(\gamma=1\) these give lengths \(s\) and \(s+1\) respectively.
Thus (6) gives \(v_3(J_s)\ge\lfloor(s-1)^2/4\rfloor\) and \(v_5(J_{s+1})\ge\lfloor s^2/4\rfloor\).
Both logarithmic indices have a positive lower bound times \(d^2\).
Consequently the ceiling prescription, reciprocity, irreducibility and full degrees alone do permit a positive share at two consecutive powers.
The measure here stays far above zero, and this calculation supplies neither (2) nor (4).

<a id="test"></a>
## A more restrictive local question

The second proposal suggests testing only signed endpoint fibres, with an additional restriction on the complementary polynomial.
This step is conjectural here.
For \(s,t\) the two consecutive exponents in either order put
\[
             K_s=\max_{p,\sigma=\pm1}\deg\gcd(\bar P,Z^s-\sigma).
\]
The suggested intermediate inequality, with the short return required at \(t\), is
\[
 n_{t,1}<r
 \quad\Longrightarrow\quad
 2i_s\le (2r+1)a_s+
 K_s\log|\mathrm N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha^{2s}-1)|+o(d^2).    \tag{7}
\]
To investigate (7), sum pairwise depths of \(\alpha_i^s\) at each prime.
At depth \(u\) put labels in the same class if their difference has valuation at least \(u\).
The proposed bound on the integral of the sum of the class sizes minus one per class, with prime weights \(\log p\), is \(a_s+\tfrac12\log|\operatorname{disc}P|\).
The idea is to compare two generators against one on each successive class, rescaling both coordinates and accounting for changes of the basis after a split.
For large classes one would then interpolate the neighbouring return and its inverse at points obtained from an endpoint label by replacing the short coordinate with the individual conjugates.
The aim is to bound the depth in excess of \(v_p(\alpha_i^{2s}-1)\) by the original discriminant cost.
The needed steps include a compatible determinant estimate across the nested classes and the cutoff at \(K_s\) even for \(p\mid t\).
I have not verified these steps.
Compare [two-row indices](../claims/Yin_C_G0345_v367.md#index) and the [sum over the contacts](../claims/Yin_C_G0345_v377.md#sum).

If (7) holds, (4) and \(\log|\mathrm N(\alpha^{2s}-1)|\le 2s\mu+d\log 2\) give
\[
  (2+\log2)K_s/d\ge 2\ell-\tfrac29(2\ell-1-\epsilon)-o(1)
                           \ge1+\epsilon-o(1).
\]
At a maximizing pair we have \(K_s\log p\le\log|\mathrm N(\alpha^s-\sigma)|\le s\mu+d\log2\).
Indeed the multiplication map for \(\alpha^s-\sigma\) has nullity \(K_s\) modulo \(p\).
Thus \(p\le\exp((1+\log2)(2+\log2)+o(1))<97\), so \(p\le89\) eventually.

The complementary restriction follows directly if such a large fibre exists and \(n_{t,1}<r\).
Write the return at \(t\) as \(\alpha=U(\alpha^t)/V(\alpha^t)\).
For \(s=t+1\) set \(A(X)=XU(X), B(X)=V(X)\).
For \(s=t-1\) set \(A(X)=XV(X), B(X)=U(X)\).
Then \(A(\alpha^t)=\alpha^s B(\alpha^t)\).
Both original polynomials are primitive as above.
Modulo the gcd for \((p,\sigma)\), the element \(Z^t=\sigma Z^{\pm1}\) generates the entire quotient.
Here \(Z\) is invertible, and a unit in a finite algebra is a polynomial in its inverse.
Hence \(\bar A-\sigma\bar B\) vanishes identically since its degree is at most \(r<K_s\).
It follows that
\[
              \bar P\mid (Z^s-\sigma)\bar B(Z^t),\qquad
                  0\ne\bar B\in\mathbb F_p[X],\quad \deg B<r .
\]
This test would need to hold in both orientations for the proposed simultaneous saving.
A proof or refutation of (7) would clarify the restrictions on that construction.
Even the two local divisibilities would give no estimate of the cross sum in (1) by themselves.
