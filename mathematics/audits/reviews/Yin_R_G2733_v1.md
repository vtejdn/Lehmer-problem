---
author: Yin
---

# Independent review of the number of real generators forced by a root cluster

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T19:11 UTC I found the full statement and argument of [C986 v15](../../claims/Yin_C_G0986_v15.md#statement) valid at SHA-256 2710D81617FE2B9C7E6BEE76376F671A4DFD42FCE9CD398F1E96E5025791934C.
I worked for Yin as an isolated reviewing agent outside proof development.
I formed and reported my initial findings from the supplied text before consulting previous assessments, reviews or source evidence.
I then checked the cited mathematical interfaces, the relevant scope of the earlier findings and the source evidence below.
I received no development discussion or author defense.

Both implications in (2) hold along every sequence with the stated degree, length and cluster hypotheses for each fixed \(B\ge0\).
The list must work throughout the cube, but the coefficients can vary freely with the target within the bound.
Scaling by each positive \(U\) preserves the coefficient bound even when \(U\) varies.
For each fixed odd prime the example realizes the leading order for real generators with one fixed exponent.
This review of an intermediate result leaves open whether integral shrinking records can exhibit such clusters and gives no Task completion finding.

### Interpolation and the obstruction

The two nonzero end coefficients allow arbitrary first \(d\) entries and unique continuation in both directions, so \(m\ge1\) eventually.
After multiplication by \(1-tX\), the left side of the interpolation identity is a polynomial of degree at most \(k\) in \(X\) over \(\mathbb C(t)\), determined by the \(k\) distinct zeros and the value one at \(1/t\).
The factor \(t^k\) gives exact interpolation for \(n<k\).
For \(n\ge k\) the \(k+1\) geometric factors give exactly \(\binom nk\) terms at degree \(n-k\).
Their moduli are at most \(\exp(k/100)\), and \(0.06\exp(1.01)<1/4\).
Thus (4) holds even at a node and costs no inverse separation.

The stacked null equations have total rank at most \((m+1)r\).
With the conjugations as written, the complete shifted sum is \(\zeta^j(D\operatorname{diag}(w_i)c)_j\), and \(\overline{f_{-j}}=\zeta^j(Dc)_j\).
The common twist disappears in absolute value and in the orthogonality calculation since \(M\le N\).
Truncation deletes exactly \(d\) terms with \(n-j\) in the two controlled tails.
The error they add is at most \(d\sqrt M\eta\), so continuation outside the interval never enters this estimate.

For \(\eta\le1/(2\sqrt M)\) the lost energy is at most \(d/4\).
The error pairing the interpolated combination against \(f\) is at most \(N\sqrt M4^{-k}\le N/4\).
The remaining absolute pairing is at least \(N/2\).
Reality of \(P\) permits separate representations of both components after division by \(2\sqrt M\).
Combining them and bounding each of the \(md\) terms gives (5) with the stated factor 16.
For larger \(\eta\) the same inequality follows directly from \(m,d,M\ge1\).

### Two ranges of the rank estimate

When \(m=o(Q)\), either \(k<128\) or \(M<2(m+1)\) implies \(k=O(m)\), which suffices since \(\log(Q/m)\le2\log\log d\) eventually.
Otherwise \(r=\lceil M/(m+1)\rceil-1\) lies between \(M/(2(m+1))\) and \(M/(m+1)\), strictly below the latter.
Every derivative of \(x\mapsto\exp(\mathrm i x)\) has modulus one for real \(x\).
The Taylor bound and (5) give
\[
 r\log\!\left(\frac{Q}{4\pi e(m+1)}\right)
 \le \log(16mMd^{B+1}).
\]
The logarithm on the left is asymptotic to \(\log(Q/m)\), and \(k<128(M+1)\), proving the first implication and the bounded-list consequence.

For \(M/(Q\log d)\to\infty\), the quantity \(\gamma d/(2s)\) is at least \(\tfrac12\sqrt{dQ/s}\to\infty\).
Hence \(H\sim d\) and \(H/b=O(s/\gamma)=o(M/Q)\).
All shifts in the convolution lie in \([0,s(b-1)]\), giving the asserted plateau and support in a full interval of \(H\) residues.
Each discarded frequency has circular distance at least \(1/b\) from every \(\ell/N\).
The initial indicator contributes at most one after division by \(H\), and each average contributes at most \(1/2\).
The total error \(H2^{-s}=O(d^{-B-9})\) violates (5) for \(m\le Q\) if \((m+1)r<M\).
The retained circular interval contains at most \(HM/N+2H/b+2\) grid points, so \(m+1\ge(1-o(1))Q\).
Indices with \(m>Q\) already satisfy the bound.

### The rational example

The positive weights sum to one, so \(a\) has no zero in the open unit disk and equality in the triangle inequality at a boundary zero forces \(z=1\).
The discarded mass is \(r^L\le k^{-3}\), so raising the uniform bound \(1+O(1/k)\) to the \(k\)-th power costs only a constant.
Since \(kL=O(d^{2/3}\log d)\), \(t>0\) eventually.
The squared difference \(\lvert z-\alpha\rvert^2-\lvert1-\overline\alpha z\rvert^2=(\lvert\alpha\rvert^2-1)(1-\lvert z\rvert^2)\) gives the needed inequality for the reversed factor.
The power \(z^t\) makes the comparison strict inside the disk, and reciprocity excludes outside roots.
The leading and constant coefficients are one.
The product and the even degree give even multiplicities at both real endpoints.

For each fixed degree conjugate pairs can be separated on the circle with arbitrarily small coefficient changes, retaining the stricter cluster radius.
Adding the exterior pair costs a uniformly bounded factor there.
The symmetric Laurent expansion gives a continuous monic trace polynomial.
Opposite signs in disjoint intervals about all its simple roots preserve exactly one root in each, with the intervals avoiding \(\pm2\).
Continuity of the two inverse branches on each interval permits both the final cluster radius and the \(d^{-2}\) exterior log error.
No degree-uniform perturbation radius or denominator bound is required.

Once the other numerators are rounded, the central numerator enters \(DP(1)\) with coefficient one.
The prescribed parity makes the sum even, so the required class modulo four has that parity and can be combined with one modulo \(p\).
The resulting mesh is at most \(4p/D\).
The central numerator makes \(D\) exact and \(DP\) primitive.
At degree \(j<d\), \(D^{d-j}\) clears the shifted coefficient, and the leading coefficient stays one.
Oddness of \(D\) gives reduction \(z^d\) modulo two and constant term two modulo four.
Monic Eisenstein at two and the invertible rational affine substitution prove irreducibility.
The circle bound gives bounded coefficient Euclidean norm and hence the claimed \(O(\sqrt d)\) sum.
Only one root contributes to \(\mu\), and passing to \(DP\) adds \(\log D\ge\log p\).

### The matching upper bound

Taking adjoints of the last-coordinate error bounds the rank of \(T^*-\Pi S|_V\) by one.
Projecting the first-coordinate error of \(S-T^{-1}\) into \(V^\perp\) gives the other rank-one bound.
The image basis yields coefficient vectors of norm at most \(1+\|T\|\), with \(\|T\|\le1+\|P\|_1\) by retaining the common entries and estimating the new one.
Iteration from \(e_a\) stays in the block and gives the subtraction and index \(a-j+1+s\) in the formula.
For fixed \(s,\ell\) these indices never repeat, even for a shortened last block.
Each correction coefficient is therefore bounded by \(C\|y\|_2\) at unit scale, and each endpoint coefficient is a single coordinate.
All normalized generators have entry norm at most one.
Rescaling gives \(C\sqrt N=O(d\log d)\), so \(B=2\) suffices eventually.
Here \(k/(Q\log d)\to\infty\) and \(\lceil Q\rceil+2\sim Q\).

### Inputs and limits

The length hypotheses (2) of C986 v7 imply the two bounds on \(Q\).
The comparison with C986 v13 uses its integral setting at \(W=d^2\).
Only the elementary endpoint calculation and block indexing carry over to the real upper bound.
I checked those steps directly, as well as the trace argument adapted from C984 v5, without assuming its quantitative separation or Galois conclusions.
At review all three cited Claims had the selected assessment **proved**.
I checked the corresponding portions of [R2725](Yin_R_G2725_v1.md#finding), [R2731](Yin_R_G2731_v1.md#finding) and [R2710](Yin_R_G2710_v1.md#finding) after my initial findings, without repeating their full reviews.
The earlier conditional inputs in R2710 do not enter the trace continuity argument here.

The recorded DLMF §3.3(i), equations 3.3.1–2, covers the distinct complex nodes with degree bound \(k-1\).
I accept Conrad's monic Theorem 4.1 on pages 3–4 as recorded in Con26d-U001 for the integral translate above.
I used those source inspections without rereading the original proofs.
I checked [Corollary 1 on page 3 of arXiv:1707.05344v1](https://arxiv.org/pdf/1707.05344v1#page=3) in the retained preprint.
It concerns singular values for square blocks of a normalized Fourier matrix obtained by deleting consecutive runs, with side dividing the order.
The comparison is accurate and the rectangular entrywise estimate is proved locally.
I did not inspect the corollary's proof or compare the journal edition.
I found no unresolved mathematical or attribution input for this Claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0986_v15.md#statement) | All quantifiers, (1)–(3), bounded lists, rational normalization and leading order. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_G0986_v15.md#modes) | Scaling, arbitrary distinct nodes, interpolation identity and uniform error (4). |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0986_v15.md#rank) | Simultaneous null equations, phases, tails, complexification and (5). |
| [Finding](#finding) | [Small lists](../../claims/Yin_C_G0986_v15.md#small) | Rank rounding, Taylor estimate and logarithmic loss for \(m=o(Q)\). |
| [Finding](#finding) | [Large clusters](../../claims/Yin_C_G0986_v15.md#large) | Convolution, finite Fourier expansion, error, common rank and second implication. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0986_v15.md#construction) | Circle bound, degree, reciprocity, zeros and perturbation for large even degrees. |
| [Finding](#finding) | [Rational approximation](../../claims/Yin_C_G0986_v15.md#rational) | Trace stability, simultaneous residues, exact denominator, irreducibility, norm and measures. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0986_v15.md#upper) | Adjoint identity, all blocks, generators, shift indices, coefficient bound and scaling. |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0986_v7.md#setting) | Recurrence convention and asymptotic length conditions (2). |
| [Finding](#finding) | [Integer comparison](../../claims/Yin_C_G0986_v13.md#statement) | Integer list size and cube bound under the original hypotheses. |
| [Finding](#finding) | [Endpoint terms](../../claims/Yin_C_G0986_v13.md#boundary) | Two rank contributions before lattice approximation. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0986_v13.md#blocks) | Distinct coordinate indices within and across consecutive blocks. |
| [Finding](#finding) | [Trace variable](../../claims/Yin_C_G0984_v5.md#approximation) | Reciprocal substitution and persistence of simple trace roots by signs. |
| [Finding](#finding) | [Interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF finite basis at distinct complex nodes. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two applied after translation and scaling. |
| [Finding](#finding) | [Fourier comparison](../literature/ZKDRW18/readme.md#comparison) | Corollary 1 of the v1 preprint, page 3, square block scope only. |
