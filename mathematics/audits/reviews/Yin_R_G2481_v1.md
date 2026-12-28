---
author: Yin
---

# Independent review of delayed Salem inverses and their exterior roots

## Finding

At 2026-12-28T10:18 UTC an isolated Codex reviewer for Sheng Yin checked both complete arguments in G0961.
The reviewer had no role in their development and received the fixed candidates, their identifiers and the requested scope.
The reviewer formed and reported initial findings from the mathematics before consulting earlier assessments and reviews of the inputs.
No drafts, development discussions or author defenses entered the review.

### Version 1

The three inequalities in (2), the general filter estimates, (8), the common-factor restriction and the rational construction hold as stated.
The reviewed file had SHA-256 `2063EEC927CDC0E4E76FD3180F81AE30B83824DACD4B4E9BE94F0E8331AEC6C7`.

With \(P\nmid Q\), every common irreducible factor of \(Q,Q^*\) divides the cyclotomic part of \(D\) with at least the common multiplicity.
Monic division preserves the denominator bound, and inversion of the removed factor contributes just its constant sign.
The degree of the reduced circle map is \(N-2k\) even if \(Q(0)=0\), since the zeros at zero count in the numerator and \(Q^*(0)=1\).
Displacing the target slightly gives local degrees \(0\) at even orders and \(\operatorname{sgn}c_\xi\) at odd orders.
Subtracting their sum from \(N-2\) gives \(2\sum_\xi b_\xi=2(k-1)\).
Conjugate points have equal deficits, and oddness of the local phase at a real endpoint excludes an even order there.

Inversion preserves \(J(z)\,dz/z\), so the residues at zero and infinity together supply \(2a_j\) for the inserted monomial \(z^j\), including \(j=0\).
On the circle the product \(A(z)A(1/z)\) has positive leading coefficient in the even order \(2u\).
If a pole survives, then \(2u=m_\xi-1\) and \(c_\xi>0\).
The factor \(dz/z=i\,dt\) and the multiplier \(-1/2\) give the asserted positive weight.
The sign choice makes both off-circle weights positive without introducing any further poles on the support.
For integral \(A\), scaling by \(B\) gives integral moments of every nonnegative order with nonzero outgoing mass and variation exactly \(B\mathcal L(H_A)\).
These are the hypotheses of the unrestricted torsion estimate.

At \(k=1\) the squared norms are at most two.
At \(k=2\) the sole deficit occurs at a real endpoint, and the extra factor \(1-z\) gives squared norm six at \(1\) or two at \(-1\).
Only degree two at delay two can add the term bounded by \(2|Q(0)|\).
The grid filter has coefficient length at most \(2^j\) and the extra sign factor at most doubles that length.
For the real filter and \(n>\ell\), the convolution at \(n-\ell-1\) uses indices in \((-n,n)\), giving \(w\lambda^{n-\ell-1}\le2h_0\).
The truncated product at index \(s\) therefore has coefficient bounded by \(4h_0\lambda^{s+1}\) after subtracting the possible zeroth moment.
Summing the majorant for the \(2\ell\) reciprocal linear factors gives the binomial in (8), also for a constant filter.
This division requires no integrality of the real filter.

In the common-factor case, the nonzero integer constant forces each remaining nonconstant integral factor to have an exterior root.
Nonreciprocity leaves a nonconstant seed, so the one remaining exterior root forces irreducibility.
After reflection if needed, the sign at one excludes the positive associate, and a reciprocal seed would divide a cyclotomic product despite its exterior root.
The sharp negative-associate bound thus applies for \(n\ge2\).
Expansion verifies both the example with \(z-2\) and the delay-seven plastic example.
For the rational construction, \(0,\pm1,\ldots,\pm n\) are distinct modulo \(2n+1\).
The choice of \(c\) and the bound on \(B\) give positive grid weights and \(0<|S_n+c|/B<1\), including for \(n=1\).
All scaled moments are integral by grid orthogonality.
The expansion at zero gives \(BQ\) integral, the value at infinity gives monicity, and the genuine poles give coprimality with \(D\).
Every circle crossing is then positive and simple, forcing \(k=1\).

### Version 2

At fixed \(D,n\) and fixed prescribed coefficients, the real solutions with \(k<p\) are bounded and the integral ones admit finite enumeration.
The coefficient estimate (5) holds uniformly in the padding for \(h=0,\ k<n\) under the stated circle-root condition.
For \(C=z+1\) and \(1\le p=n+h\le m\), every integral prescription with nonzero constant when prescribed admits infinitely many irreducible integral solutions with \(k=p\).
The reviewed file had SHA-256 `737A635CAA531BE0A483524EC9A8282FBCF9D41158131E4FEFD9FF944828A82C`.

The difference relation fixes the highest \(p\) slots when available and leaves a normalized nonzero limit of degree at most \(r-p\) along an unbounded subsequence.
On every sufficiently large fixed circle the limit dominates the approximation error, so at least \(p\) roots escape.
This holds with repeated or common factors.
Within a chamber a circle zero could occur only at a tested root of \(D\).
Pairing slots in formal degree \(N-2p\) gives dimension \(t\), including the central coefficient precisely for negative \(\epsilon\) when the formal degree is nonnegative and even.
For \(t>0\) the selected endpoint zeros of a difference have even order, and the other \(2-u\) forced zeros of \(U\) are disjoint from the selection.
The resulting count \(2t+2-u=N-2p+2\) proves uniqueness at the selected orbits.
Strict feasibility identifies the weak polytope with the closure, and moving to higher active rank in both directions proves the convex hull assertion.
At \(t=0\) the affine solution is already unique if it exists.

Removing integral common factors preserves the low prescription by division modulo \(z^h\), with a compatibility test when it determines the quotient.
Removing \(P\) subtracts one exterior root.
For a purely cyclotomic remainder the winding deficit sums to the remaining exterior count \(k\) because all \(N\) roots are on the circle.
The vertex argument needs only the affine equations and the signs and works unchanged.
For \(h=0\), equality \(\deg D_1=2n\) leaves positive reversal sign because every forced endpoint has been removed or none was present.
The central contributions then add, giving \(2\|Q_1\|_1=\|D_1\|_1\) as in the disjoint case.
The bound \(\prod_{D_1(\alpha)=0}(1+|\alpha|)\le2^{2n}\lambda\) counts roots with multiplicity.
Each inverse root has modulus at most \(\lambda\), so the geometric series give the coefficient majorant \(\lambda^j\binom{j+2n-1}{2n-1}\) for \(1/D_1\).
Convolution with \(Q_1\) and convex averaging give (5).
The unit constant of \(D\) preserves the common denominator of the series.

For \(C=z+1\) the low free choices and high solved slots partition the coefficients because \(N=2m+1\).
The variations (6) have the required symmetry and dimension \(m-p+1\).
Differentiation at the simple zeros of \(F\) gives the sign of \(-F'/G\), with one contribution at \(-1\) and two per nonreal orbit.
Zeros of a nonzero limiting \(V\) among the nodes can be assigned strict signs by interpolation within the degree bound.
Conversely the rational gap roots and additional roots below two produce a direction of exact degree \(m-p\), including a constant when \(p=m\).
The prescribed initial block of signs incurs weighted deficit \(p-1\) for either parity.

At \(h>0\) the prescribed constant of \(Q_0\) is nonzero, and at \(h=0\) the constant of \(H\) is nonzero.
Every nonzero root of \(H\) is on the circle away from the zeros of \(D\), so it cannot be a root of \(Q_0\).
Thus a monic integral factor confined to bounded roots is one of finitely many and cannot recur at two parameters.
This argument covers even bounded roots lying outside the disk.
For large \(T\) every proper factorization would have a nonconstant factor omitting the unique simple root approaching one.
Its value at one grows uniformly in modulus, since it contains an escaping root and the other distances are bounded below in fixed degree.
This contradicts divisibility of \(P(1)\).
An escaping root also precludes reciprocity since a reciprocal seed would divide \(D\).

### Sources and limits

The direct mathematical inputs and comparisons below match their uses.
The independent findings on [integral moments](Yin_R_G1453_v1.md#finding) and [the sharp delay](Yin_R_G1400_v1.md#finding) cover the two substantive earlier estimates at the versions used.
The varying-seed comparison assumes a nonzero constant, and the delay-one simplex concerns positive constants at least two.
Neither restriction is imported into the general boundedness proof.
The real-coefficient crossing argument needs only the absence of circle zeros of \(Q\) after reduction.
The half-degree identities and the factor argument at one were checked directly at their uses.
No unresolved source issue was found at this scope.
The review did not repeat the underlying root-lattice classification, audit the original proofs of standard elementary tools, implement the enumeration or assess Task completion.
Finiteness at fixed padding gives no bound on the choice of padding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Small exterior counts](../../claims/Yin_C_G0961_v1.md#statement) | All hypotheses, three ranges, denominator dependence and constants. |
| [Finding](#finding) | [Signed crossings](../../claims/Yin_C_G0961_v1.md#crossings) | Reduction, twists, multiplicities, endpoints, winding and the real-coefficient use in version 2. |
| [Finding](#finding) | [Bilateral moments](../../claims/Yin_C_G0961_v1.md#moments) | Both Laurent tails, constant term, residue normalization and reciprocal weights. |
| [Finding](#finding) | [Integral filters](../../claims/Yin_C_G0961_v1.md#filter) | Pole orders, signs, integrality, torsion grids and all bounds in (2), (6) and (7). |
| [Finding](#finding) | [Uniform tail](../../claims/Yin_C_G0961_v1.md#uniform) | Real filter, outgoing weight, truncation, division and all indices in (8). |
| [Finding](#finding) | [Common factor](../../claims/Yin_C_G0961_v1.md#limitations) | Example, nonzero constant, reflection, associate sign, maximal delay and attainment. |
| [Finding](#finding) | [Rational construction](../../claims/Yin_C_G0961_v1.md#rational) | All delays, grid weights, common denominator bound, polynomial identities, exterior count and limits. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0961_v2.md#threshold) | Fixed prescriptions, escape, boundedness, finiteness and the range of sharpness. |
| [Finding](#finding) | [Chambers and vertices](../../claims/Yin_C_G0961_v2.md#vertices) | Repeated roots, endpoints, dimension, deletion, uniqueness, convex hull and integral enumeration. |
| [Finding](#finding) | [Quotient estimate](../../claims/Yin_C_G0961_v2.md#uniform) | Free constant, overlap sign, coefficient majorant, cancellations and finite initial segments. |
| [Finding](#finding) | [Sharp families](../../claims/Yin_C_G0961_v2.md#sharp) | Integral base, all admissible sign vectors, both directions, parity and exact exterior count. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0961_v2.md#irreducibility) | Full positive integer tail on each constructed ray, fixed value, nonreciprocity and scope. |
| [Finding](#finding) | [Varying seeds](../../claims/Yin_C_G0345_v3.md#statement) | Motivation for the delay scale with nonzero constant. |
| [Finding](#finding) | [Pisot returns](../../claims/Yin_C_G0147_v186.md#returns) | Comparison for Pisot minima at either sign and positive delays. |
| [Finding](#finding) | [Delay-one inverse](../../claims/Yin_C_G0345_v31.md#statement) | Integral comparison for Salem numbers up to two. |
| [Finding](#finding) | [Cyclotomic crossing](../../claims/Yin_C_G0147_v142.md#sign) | Local signed degree and multiplicity comparison. |
| [Finding](#finding) | [Canonical half](../../claims/Yin_C_G0904_v27.md#poles) | Simple crossings and the orientation of the residue marks. |
| [Finding](#finding) | [Unrestricted torsion](../../claims/Yin_C_G0147_v186.md#torsion) | Integral nonnegative-index moments, nonzero exterior weight, total variation in (5) and Fourier correction comparison. |
| [Finding](#finding) | [Maximal delay](../../claims/Yin_C_G0147_v146.md#statement) | Negative cyclotomic associate of a nonreciprocal Pisot minimum for delay at least two and equality at seven. |
| [Finding](#finding) | [Half-degree choices](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | The two integral unit constants and reciprocal identity (9)–(10). |
| [Finding](#finding) | [Open simplex](../../claims/Yin_C_G0345_v4.md#simplex) | Fixed positive constant at delay one, strict residue and endpoint inequalities as comparison. |
| [Finding](#finding) | [Fixed value at one](../../claims/Yin_C_G0345_v35.md#irreducible) | Factor obstruction with the new proof that each nonconstant factor contains an escaping root. |
