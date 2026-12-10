---
author: Yin
---
# Large discriminant ratios on power windows with equidistributed arguments

For a monic polynomial \(P\) of degree \(d\) with distinct roots, write \(\delta(P)=d/|\operatorname{disc}P|^{1/d}\).
For a list of \(d\) points, write \(P_b\) for the monic polynomial whose roots are their \(b\)-th powers and \(B_p(a)=\sqrt{\delta(P_a)\delta(P_{ap})}\) whenever both discriminants are nonzero.
Fix \(0<u<v\), a prime \(p\), and an integer \(N\) tending to infinity.
Write \(J_N=\{a\in\mathbb Z_{\ge1}:uN<a<vN\}\), of cardinality \((v-u)N+O(1)\).

<a id="cyclotomic"></a>
## Integral orders with constant indices throughout the window

For each \(N\) there is a squarefree conductor \(r\) such that, starting from \(\zeta_r=e^{2\pi i/r}\), all \(a\in J_N\) satisfy
\[
 P_a=P_{ap}=\Phi_r,\qquad
 [\mathbb Z[\zeta_r]:\mathbb Z[\zeta_r^a]]
 =[\mathbb Z[\zeta_r]:\mathbb Z[\zeta_r^{ap}]]=1,\qquad
 B_p(a)=\delta(\Phi_r)\ge N.                                    \tag{1}
\]
Indeed take \(r\) to be a finite product of distinct primes \(\ell>\max\{p,pvN,3\}\).
Then \(a\) and \(ap\) are invertible modulo \(r\), so their powers permute the primitive roots and generate the original order.
For \(d=\varphi(r)\) the [cyclotomic discriminant formula](../audits/literature/Bel17/Yin_U002.md#bel17-u002) gives
\[
 \delta(\Phi_r)=\prod_{\ell\mid r}(1-\ell^{-1})\ell^{1/(\ell-1)} .
\]
The logarithm of each factor is \((\log\ell-1)/\ell+O((\log\ell)/\ell^2)\), hence is at least \(1/\ell\) for all sufficiently large primes.
The prime reciprocal sum diverges beyond any fixed starting point, so \(r\) can be chosen to satisfy (1).

For \(b=a\) or \(b=ap\) the full power sum at each frequency \(1\le |k|\le pvN\) is exactly \(\mu(r)=\pm1\).
Indeed \(kb\) is coprime to \(r\), and Möbius inversion of the sum over all \(h\)-th roots for \(h\mid r\) gives \(\sum_{(j,r)=1}\zeta_r^{jkb}=\mu(r)\).
The normalized Fourier coefficients at all these frequencies have absolute value \(1/d\), and the angular measures tend weakly to the uniform circle measure as \(N\to\infty\).
After deleting \(o(|J_N|)\) indices, the mean of \(\min\{B_p(a),N\}\), taken with denominator \(|J_N|\), is \(N(1-o(1))\).
These are actual irreducible integral polynomials, with full degrees throughout the displayed window.
The starting point has logarithmic Mahler measure zero, so \(J_N\) here is a prescribed exponent interval.
Moreover \(D_p(\zeta_r^a)=0\) because \(p\) permutes the primitive roots.

<a id="polygons"></a>
## An archimedean example separating the mixed resultant from the discriminants

Choose a prime \(q>\max\{p,pvN,3\}\), which can be taken arbitrarily large.
For \(\sigma,\tau\in\{-1,1\}\) set
\[
 w_{\sigma\tau}=\exp\!\left(\frac{\sigma}{2N}
                                  +\frac{i\tau}{2N^2}\right),\qquad
 F(X)=\prod_{\sigma,\tau}(X^q-w_{\sigma\tau}),\qquad d=4q .
\]
The roots are invariant under both conjugation and inversion.
The two exterior \(q\)-gons contribute \(2q/(2Nq)=1/N\) to the sum of positive logarithmic moduli.
Thus \(J_N\) now is precisely the exponent window in which the powered list has total logarithmic measure in \((u,v)\).
For \(b=a\) or \(b=ap\) with \(a\in J_N\), one has \(\gcd(b,q)=1\), so each powered block is the full regular \(q\)-gon of roots of \(X^q-w_{\sigma\tau}^{\,b}\).
For every arc, its normalized proportion on each such polygon differs from normalized arc length by at most \(1/q\).

Write \(w_1,\ldots,w_4\) for the four parameters \(w_{\sigma\tau}\), and put \(F_b=\prod_j(X^q-w_j^b)\).
For all sufficiently large \(N\) these four parameters remain distinct after each indicated power.
The absolute discriminant of \(X^q-x\) is \(q^q|x|^{q-1}\), and the absolute resultant of \(X^q-x,X^q-y\) is \(|x-y|^q\).
Since \(\prod_j|w_j|=1\), the product discriminant formula gives
\[
 |\operatorname{disc}F_b|^{1/(4q)}
      =q\prod_{j<k}|w_j^b-w_k^b|^{1/2},\qquad
 \delta(F_b)=4\prod_{j<k}|w_j^b-w_k^b|^{-1/2}.                     \tag{2}
\]
For the two pairs with the same \(\sigma\), the distances are \(2e^{\sigma b/(2N)}|\sin(b/(2N^2))|\), both comparable to \(1/N\).
Each of the four remaining distances lies between \(e^{u/2}-e^{-u/2}>0\) and \(2e^{pv/2}\).
Thus \(\delta(F_a)\), \(\delta(F_{ap})\) and \(B_p(a)\) are all comparable to \(N\), with constants depending only on \(p,u,v\).
Equation (2) gives \(|\operatorname{disc}F_b|^{1/d}\asymp_{p,u,v}q/N\), so every one of these discriminants can simultaneously exceed one in absolute value.

The normalized mixed resultant is uniformly bounded on this same window.
For each root \(z\) of \(X^q-w_j^a\), one has \(F_a(z^p)=\prod_k(w_j^{ap}-w_k^a)\).
Therefore
\[
 \left|\prod_{F_a(z)=0} F_a(z^p)\right|^{1/d}
      =\prod_{j,k=1}^4|w_j^{ap}-w_k^a|^{1/4}
      \le (2e^{pv/2})^4.                                           \tag{3}
\]
Each mixed factor is bounded below by the positive minimum of \(|e^{\sigma p x/2}-e^{\sigma' x/2}|\) over \(u\le x\le v\) and \(\sigma,\sigma'\in\{-1,1\}\).
Hence even with the stated power-window discrepancy and exact radial measure, replacing this mixed resultant by the paired discriminant in the [two-block upper bound](Yin_C_G0911_v3.md#critical-index) can lose a factor comparable to \(N\).

The unperturbed polygons have root-of-unity quotients within each block.
For each fixed \(N,q\), keep the exterior moduli fixed, move the exterior angles in conjugate pairs, and take the inverses of the resulting exterior roots for the interior list.
Apart from a countable union of proper angle hyperplanes, distinct roots of the same modulus then have angular difference outside \(2\pi\mathbb Q\).
Distinct moduli already exclude a root-of-unity quotient.
One may choose the changes arbitrarily small, preserving the initial measure \(1/N\) and preventing collisions under every positive power.
All discriminants and mixed resultants in the finite window vary continuously, so their estimates persist, with adjusted absolute factors.
By keeping the powered angular movements below \(1/q\) radians, the normalized arc discrepancy also stays \(O(1/q)\).
Both the original and perturbed lists serve as archimedean comparisons.
The construction imposes no integral polynomial or integral trace condition on those lists, and neither example supplies an upper moment estimate for the nontorsion algebraic units in the prescribed positive measure interval.

## Assessment history

### Decision index-comparison-examples

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:02 |
| status | proved |
| reason | The conductor choice, power traces and indices, polygon determinants and the perturbation preserving distinct powers passed independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Integral orders](#cyclotomic) | Integral examples with large discriminant ratios on long exponent windows. |
| argument | [Cyclotomic calculation](#cyclotomic) | Coprimality, discriminants and exact traces. |
| argument | [Polygon comparison](#polygons) | The positive-measure archimedean comparison, its discriminants, mixed resultant, discrepancy and generic perturbation. |
| dependency | [Cyclotomic discriminant](../audits/literature/Bel17/Yin_U002.md#bel17-u002) | Formula at the stated squarefree conductors. |
| dependency | [Index observable](Yin_C_G0911_v3.md#critical-index) | Quantity compared to the normalized mixed resultant. |
| review | [Independent examination](../audits/reviews/Yin_R_G1131_v1.md#finding) | Both mathematical sections at their stated scopes. |

## Current assessment

[Selected decision](#decision-index-comparison-examples)
