---
author: Yin
---

# Frobenius resultants of fixed powers of the negative plastic completions

<a id="squares"></a>
## The exact resultant when comparing the square and fourth power

Let \(N=60h+8\) for \(h\ge0\), \(d=N+2\), \(f(z)=z^3-z-1\), \(g(z)=1-z^2-z^3\), and \(P_N=(z^Nf-g)/(z-1)\).
The [negative plastic family](Yin_C_G0905_v3.md#sign-data) gives an irreducible Salem polynomial with roots \(\alpha_i\), a unique positive exterior root, and degree preservation at every positive power.
Use \(P_{[a]}(x)=\prod_i(x-\alpha_i^a)\) and \(D_r(Q)=\prod_{Q(w)=0}Q(w^r)\).
For each \(a\ge1,\ r\ge2\), multiplication of the differences of \(a\)-th powers gives
\[
 |D_r(P_{[a]})|=\prod_{\zeta^a=1}\prod_i|P_N(\zeta\alpha_i^r)|.
 \tag{1}
\]
The possible constant factors in replacing \(\alpha_i^{ar}-\alpha_j^a\) by \(\prod_{\zeta^a=1}(\zeta\alpha_i^r-\alpha_j)\) have modulus one.
At \(a=r=2\) the [two signed evaluations](Yin_C_G0905_v3.md#two-resultants) give
\[
 D_2(P_{[2]})=4^d(N-7)^2 .
 \tag{2}
\]
Indeed the two real roots of the powered polynomial are a positive reciprocal pair and each squared value lies beyond the interval they span, where the polynomial is positive.
All its other roots occur in nonreal conjugate pairs, giving positive squared moduli in the product.
This sign argument applies to all the positive powers considered here.
Thus \(d^{-1}\log D_2(P_{[2]})=\log4+2\log(N-7)/d\), approaching the [normalized divisibility floor](Yin_C_G0911_v1.md#digits) at the comparison \(2,4\).
The [ordering defect at the same comparison](Yin_C_G0917_v11.md#fourth) is \(\Theta(N)\).

<a id="twists"></a>
## All delays in a fixed residue class

For any fixed \(a\ge1,\ r\ge2\) and residue class \(s\bmod a\) occurring among \(N=60h+8\), define
\[
\begin{aligned}
 E_{\zeta,s,r}(z)&=\zeta^s g(z)^r f(\zeta z^r)-f(z)^r g(\zeta z^r),\\
 C_{a,s,r}(z)&=\prod_{\zeta^a=1}E_{\zeta,s,r}(z).
\end{aligned}
\]
The factors have algebraic integer coefficients and the full product is Galois invariant, so \(C_{a,s,r}\in\mathbb Z[z]\).
The coefficient of \(z\) in each factor is \((-1)^{r+1}r\), so the product is nonzero even if a leading or constant term cancels.
For \(N\equiv s\bmod a\) one has
\[
 \frac{\log |D_r(P_{[a]})|}{d}
     = m(C_{a,s,r})+O_{a,r}\!\left(\frac{\log(2N)}{d}\right),
 \tag{3}
\]
where \(m\) is logarithmic Mahler measure and the implied constant is effective.
In particular for \(a=1\) the [untwisted eliminant](Yin_C_G0905_v4.md#eliminant-limit) gives its limit along the entire progression \(N=60h+8\), simultaneously for any fixed finite list of \(r\).

At any root \(\alpha\) of \(P_N\) we have \(\alpha^N=g(\alpha)/f(\alpha)\).
Since \(\zeta^N=\zeta^s\), substitution in \(P_N(\zeta\alpha^r)\), (1), and the [unit norm of \(f(\alpha)\)](Yin_C_G0905_v2.md#signed-resultant) give
\[
 |D_r(P_{[a]})|
 =\frac{|\operatorname{Res}(P_N,C_{a,s,r})|}
        {|\operatorname{Res}(P_N,z^{ar}-1)|}.
 \tag{4}
\]
The denominator has logarithm \(\log(N-7)+O_{a,r}(1)\).
Indeed \(P_N(1)=7-N\), and the values \(P_N(\omega)\) at the other \(ar\)-th roots of unity range over a finite nonzero set by periodicity and irreducibility.
There can be no equality \(\zeta\alpha_i^r=\alpha_j\), since multiplication by a root of unity preserves absolute logarithmic height, powering by \(r\) multiplies it by \(r\), and the conjugates have the same positive height.
Also \(\zeta\alpha_i^r\ne1\), so all factors in (4) are nonzero.

Let \(\rho\) be any root of \(C_{a,s,r}\).
Neither \(f(\rho)\) nor \(g(\rho)\) vanishes.
In fact \(f,g\) are coprime, and the vanishing of one would force \(\rho,\zeta\rho^r\) to be roots of that same irreducible polynomial for a suitable \(\zeta\).
Their positive absolute logarithmic heights would then be both equal and in ratio \(r\).
For \(|\rho|>1\), the leading term \(\rho^N f(\rho)\) gives \(\log|P_N(\rho)|=d\log|\rho|+O_\rho(1)\).
For \(|\rho|<1\), the numerator tends to \(-g(\rho)\ne0\), and \(\log|P_N(\rho)|=O_\rho(1)\).
These estimates use the same dominant terms as the [untwisted evaluation](Yin_C_G0905_v4.md#resultant-evaluation).

For \(|\rho|=1,\ \rho\ne1\), let \(\eta=g(\rho)/f(\rho)\), an algebraic number on the unit circle.
Then \(\rho^N\ne\eta\) since \(P_N\) and \(C_{a,s,r}\) have no common root.
Take principal logarithms and choose the integer \(j\) for which \(\Lambda=N\log\rho-\log\eta-2j\log(-1)\) has imaginary part in \([-\pi,\pi]\), with \(\log(-1)=i\pi\).
The form is nonzero, its coefficients are \(O(N)\), and all its algebraic arguments and their field are fixed.
Omit the zero logarithm if \(\eta=1\).
The [complex logarithmic-form bound](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) gives \(\log|\Lambda|\ge-O_{\rho,\eta}(\log(2N))\).
Since \(|\rho^N-\eta|=|e^\Lambda-1|\ge2|\Lambda|/\pi\), we obtain \(\log|P_N(\rho)|=O_{\rho,\eta}(\log(2N))\), using the immediate constant upper bound as well.
The exceptional point \(\rho=1\) contributes \(\log(N-7)\).
Interchanging the two resultant arguments in absolute value adds \(d\log|\operatorname{lc}(C_{a,s,r})|\) to the sum of these evaluations over all roots, with multiplicity.
This proves (3), since the error constants range over finitely many explicitly defined algebraic numbers for fixed \(a,r\).
The off-circle estimates are effective by algebraic root separation and the geometric convergence of the smaller term.
For unrestricted \(N=60h+8\), the limiting values at fixed \(a,r\) therefore form the finite set of \(m(C_{a,s,r})\) for the occurring classes \(s\), each of which recurs infinitely often.

<a id="fourth"></a>
## The archimedean excess and exact valuation at two for the fourth power

For \(a=4,\ r=2\) one has \(4\mid N\).
The two additional twists \(\zeta=\pm i\) have the product
\[
 E_{i,0,2}(z)E_{-i,0,2}(z)=2\Phi_3(z)^2\Phi_{12}(z)^3 V(z),\qquad
 V(z)=2z^8-2z^5+z^4-2z^3+2 ,
\]
by expansion with \(i^2=-1\).
Their denominator from \((i\alpha^2-1)(-i\alpha^2-1)\) is \(\alpha^4+1\) after the unit norms of \(f\) are removed.
For \(H=\Phi_3,\Phi_{12}\) the values \(|\operatorname{Res}(P_N,H)|=1,9\), respectively, were computed in the [positive evaluation](Yin_C_G0905_v2.md#signed-resultant) and [negative evaluation](Yin_C_G0905_v3.md#two-resultants).
For \(H=\Phi_8=z^4+1\) the norm is one in both possible classes \(N\equiv0,4\bmod8\).
Indeed the residues of \(P_N\bmod H\) in these classes are \(A=2z^2+3z+2\) and \(B=1-z^2-z^3\), respectively, by the completion formula.
In \(\mathbb Z[z]/H\), their inverses are \(-3z^3+2z^2-2\) and \(z^2-z+1\), respectively, by multiplication.
Together with (2) these evaluations give
\[
 D_2(P_{[4]})=8^d\,9^3(N-7)^2\,|\operatorname{Res}(P_N,V)|.
 \tag{5}
\]
Since \(V\equiv z^4\bmod2\) and \(P_N(0)=1\), the resultant with \(V\) is odd.
Thus \(v_2(D_2(P_{[4]}))=3d\) for every \(N\).

Write \(V(z)=z^4W(z+z^{-1})\), where \(W(x)=2x^4-8x^2-2x+5\).
At the successive points \(-2,-4/3,0,1,2\) its values are \(9,-19/81,5,-3,1\).
It has four distinct roots strictly inside \((-2,2)\), so all eight roots of \(V\) lie on the unit circle.
Consequently \(m(V)=\log2\), coming from its leading coefficient.
The circle-root estimate in (3) gives \(\log|\operatorname{Res}(P_N,V)|=d\log2+O(\log(2N))\).
Inserting this into (5) yields on the full progression
\[
 d^{-1}\log D_2(P_{[4]})
      =\log16+O\!\left(\frac{\log(2N)}{d}\right).
\]
The odd part contributes \(\log2+O(\log(2N)/d)\) after normalizing its logarithm by \(d\).
Thus the exact \(2\)-adic floor at power four leaves a strictly positive limiting contribution from odd primes.

<a id="escape"></a>
## Keeping the contribution away from any finite list of odd primes

For every finite set \(S\) of odd primes there is an arithmetic progression of delays \(N=60h+8\) on which
\[
       v_\ell(D_2(P_{[4]}))=6\,{\bf1}_{\ell=3}\qquad(\ell\in S).
\]
Indeed \(P_8=z^5 S_8(z+z^{-1})\) with \(S_8=x^5+x^4-5x^3-5x^2+4x+3\), and direct multiplication gives
\[
  (-52x^3+76x^2+96x-88)S_8+
   (26x^4-12x^3-112x^2+34x+53)W=1.
\]
For each odd \(\ell\), let \(z\) denote the residue of the indeterminate in the finite ring \(\mathbb F_\ell[z]/(V)\).
Both \(z\) and \(z-1\) are units since \(V(0)=2\) and \(V(1)=1\).
The identity at \(x=z+z^{-1}\) shows \(P_8\) is a unit in that ring.
Choose \(N-8\) a multiple of \(60\), of all \(\ell\in S\), and of the multiplicative orders of \(z\) in these rings.
Then \(P_N=P_8\) in each ring by the defining quotient and \(N-7\equiv1\bmod\ell\).
Thus \(P_N\) and \(V\) have coprime reductions there, meaning their polynomial reductions have no common irreducible factor, and (5) proves the assertion.
In particular there is an increasing sequence of delays on which the contribution of primes greater than \(j\) to \(d^{-1}\log D_2(P_{[4]})\) tends to \(\log2\), by applying the construction to all odd primes at most \(j\) and using the whole-progression estimate above.

## Assessment history

### Decision twisted-power-resultants

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:03 |
| status | proved |
| reason | The fixed-power eliminants yield the full-progression asymptotics in each delay class. At the fourth-power input the dyadic valuation attains its floor and the normalized odd contribution tends to log two, including on progressions avoiding prescribed odd primes in its growing part. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Square and fourth power](#squares) | Square and fourth power. |
| argument | [Fixed residue classes](#twists) | Fixed residue classes. |
| argument | [Fourth-power input](#fourth) | Fourth-power input. |
| argument | [Escape from finitely many primes](#escape) | Escape from finitely many primes. |
| dependency | [Full-degree Salem family](Yin_C_G0905_v3.md#sign-data) | Full-degree Salem family. |
| dependency | [Two signed evaluations](Yin_C_G0905_v3.md#two-resultants) | Two signed evaluations. |
| dependency | [Divisibility floor](Yin_C_G0911_v1.md#digits) | Divisibility floor. |
| dependency | [Ordering at the second squaring](Yin_C_G0917_v11.md#fourth) | Ordering at the second squaring. |
| dependency | [Seed norm](Yin_C_G0905_v2.md#signed-resultant) | Seed norm. |
| dependency | [Untwisted eliminant](Yin_C_G0905_v4.md#eliminant-limit) | Untwisted eliminant. |
| dependency | [Untwisted root evaluation](Yin_C_G0905_v4.md#resultant-evaluation) | Untwisted root evaluation. |
| dependency | [Complex logarithmic form](../audits/literature/Wus02/Yin_U001.md#wus02-u001) | Complex logarithmic form. |
| review | [Independent review of the power resultants and prime exclusions](../audits/reviews/Yin_R_G1235_v1.md#finding) | Independent review of the power resultants and prime exclusions. |

## Current assessment

[Selected decision](#decision-twisted-power-resultants)
