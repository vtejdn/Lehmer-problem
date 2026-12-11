---
author: Yin
---

# Review of large first doubling traces on reciprocal irreducible units

<a id="finding"></a>
## The quartic parameter, the two height exclusions and extraction of a single minimum

On 11 December 2026 at 04:49 UTC an independent agent for Yin reviewed the four sections of the candidate for G0147 v129 with SHA-256 DC4CB469E3AB995D118AB970F45C4A36C32FD50A3CC9849498AA3D8AA41C29B7.
The reviewer did not develop this proof and received the filename, stated objective and topics to check.
The reviewer had previously studied first-trace constructions and developed the distinct examples of G0147 v125.
The review used the frozen candidate and its five referenced interfaces.
I find that the unconditional growth bound holds for individual reciprocal irreducible minima whose degrees are preserved under every positive power.

The trace roots of the quartic are \((1\pm\sqrt{13})/2\).
Their positions give both the exterior pair and a negative real conjugate of the quadratic discriminant, proving the degree is four.
If any root belonged to a cyclotomic field, normality and irreducibility would put all four roots in it.
In that abelian Galois field complex conjugation commuting with every automorphism would force all conjugates of the real exterior root to be real.
This excludes torsion inputs to \(z^nR(z)\), whose value at a torsion point lies in that point's cyclotomic field.
Real coefficients and coprimality exclude zeros or poles of \(R\) on the circle, and reciprocity of \(S\) exchanges the two homogeneous factors under reversal.
The top term is \(z^{ns}G^s\); the constant comes from \((G^*)^s\).
Integration on the circle gives the stated upper bound on total measure.

At each place the projective vector \((G(\beta),G^*(\beta))\) gives \(h(R(\beta))\le D h(\beta)+\log\ell(G)\), since the length of the reversed coefficient list is the same.
All four parameter heights are equal, so \((n-D)h(\beta)\le h(\lambda)+\log\ell(G)\) uniformly in the fiber.
Taking exponent parameter one in the accepted relative height theorem gives the lower bound with inverse square of the degree over each finite abelian base.
For a hypothetical nonreciprocal factor, a conjugate on the circle would also supply its inverse by complex conjugation.
Choose an embedding of the parameter field sending \(\lambda\) to a unit-circle conjugate.
All extensions to the field of \(\beta\) yield distinct off-circle roots in that fiber.
The winding number \(n+\#Z_{\rm in}(G)-\#Z_{\rm in}(G^*)\) is at least \(n-D\).
A lifted argument on one positive turn meets at least that many distinct points above the target phase, by taking the initial phase away from it and applying the intermediate value theorem.
The degree \(n+D\) leaves at most \(2D\) off-circle roots with multiplicity, giving the absolute degree bound \(2sD\).
For a torsion ratio \(\zeta\ne1\), the two fiber equations instead give a polynomial of degree at most \(2D\) with coefficient field of degree at most \(s!\) over \(\mathbb Q(\zeta)\).
An identically zero polynomial would imply \(G(z)\mid G(\zeta z)\) by coprimality; their common degree and the nonzero constant and linear terms then force \(\zeta=1\).
The resulting bound \(2s!D\) concerns the relative degree over \(\mathbb Q(\zeta)\) itself.
In each exclusion, a sufficiently large absolute \(C_0\) in (3) makes the upper height smaller than the corresponding lower bound; the quartic and its height are fixed.
This excludes distinct conjugates having equal powers regardless of any repeated factors in the ambient polynomial.

In the cyclotomic input I checked the cancellation at order one and the positive multiplicity of every \(\Phi_p\) for \(p\in V\) in \(A\).
For \(t\mid N\), the positive multiplicity \((i-j)_+\) and the sign \(\mu(t)=(-1)^{i+j}\) give the common first sum \(-\binom{2k-2}{k-1}\) by the signed Vandermonde calculation, also after interchanging the prime sets.
Squaring permutes all the surviving odd-order orbits.
The mean of the maximum of the two logarithms is half the \(L^1\) norm of their difference; the covariance of distinct terms indexed by \(p,q\) is \(\pi^2/(12pq)\).
This gives the asserted \(O(\sqrt{k})\) with absolute constants.
The selected power \(L\) of two makes both gaps \((L-a+b)/2,(L+a-b)/2\) integers exceeding two.
The common-zero equations force \(z^L=1\), since \(A,B\) have no common root.
At a place above two such a \(z\) reduces to one, whereas \(A(1)\) is odd: \(N\) is odd and \(X^N-1\) is separable modulo two, with its root one already in \(\Phi_1\).
Thus the two fiber inputs are coprime.
The polynomial \(G\) has the required nonzero linear coefficient, and its integral length is at most \(2^D e^{m(G)}\).
There are \(2k\) eligible primes below \(k^2\) for all sufficiently large \(k\) by the modulus-one prime estimate, and \(a,b\le kN\).
Hence \(D\ge k,\ \log D=O(k\log(2k))\) and a choice \(n=O((D+1)^3)\) satisfies the height exclusions.

Through index two the reversed full polynomial agrees with \(A^s\), using both gaps and \(n>2\).
Negation fixes the second sum and changes the first sum's sign, so the total difference has magnitude \(2s\binom{2k-2}{k-1}\) and occurs at index one.
Negating the conjugates preserves their torsion ratios, inversion pairing, degrees and total measure.
All factors are monic units of positive measure and degree at least two; Voutier's Corollary 2 gives a lower bound \(2/(\log(3\deg F_n))^3\) for each occurrence.
Additivity bounds the number counted with multiplicities, and the triangle inequality gives one factor with at least the total absolute difference divided by that number.
The resulting denominator is \(O(k^4(\log(2k))^3)\) after using the central binomial lower bound, which suffices for the stated \(k^7\).
Its individual total measure is at most \(C\sqrt{k}\), so its log trace growth contradicts every proposed exponent \(2-\epsilon\) in the stated range.
The conditional last paragraph obtains fixed-window divergence at index one in the positive-gap branch.
In the gap-failure branch the cited window theorem gives the first nonzero coefficient at an index that may vary, as the candidate expressly states.
The unconditional growth construction does not supply an upper bound on its individual measures independent of \(k\).

<a id="specialization-check"></a>
## A two-sided disk count for the circle specialization

At 2026-12-11T04:52 UTC a second reviewer for Yin recorded this independent check of the same fixed candidate.
This reviewer took no part in developing v129 and derived the disk count before reading the first reviewer's finding above.

Let \(a_0\) be the number of roots of \(G\) in the open disk, counted with multiplicity.
For a circle conjugate \(\lambda'\) and a positive real parameter \(t\), consider \(H_t(z)=z^nG(z)-t\lambda'G^*(z)\).
Real coefficients and coprimality with its reversal give \(|G|=|G^*|>0\) everywhere on the circle.
For \(0<t<1\), Rouché's theorem counts precisely \(n+a_0\) open-disk roots of \(H_t\).
For \(t>1\), it counts precisely \(D-a_0\), the number of open-disk roots of \(G^*\).
The degree stays \(n+D\) throughout.
Every root strictly inside or strictly outside at \(t=1\) persists on its side, with its multiplicity, for all sufficiently small perturbations.
Taking \(t\downarrow1\) bounds the number strictly inside by \(D-a_0\), and taking \(t\uparrow1\) bounds the number strictly outside by the same quantity.
This includes tangencies and multiple roots on the circle at \(t=1\).
Consequently a nonreciprocal root \(\beta\) would satisfy \([\mathbb Q(\beta):\mathbb Q]\le 2s(D-a_0)\), since all extensions of the embedding carrying \(\lambda\) to \(\lambda'\) give distinct off-circle roots.

For a torsion ratio \(\zeta\ne1\), coprimality makes an identity of the two rotated rational functions preserve the zero divisor of \(G\) under that rotation.
Its nonzero constant and linear coefficients rule this out, so the cleared polynomial gives degree at most \(2Ds!\) over \(\mathbb Q(\zeta)\).
The relative-height lower bound is uniform in \(\zeta\), and the upper height estimate excludes both possibilities at the stated threshold.
In the actual specialization the two common-zero equations give \(z^{2m+a-b}=1\), whereas \(G(z)\) reduces to the nonzero \(A(1)\) at a place above two.
The two delays exceeding two give \(F_n\equiv A^s\bmod z^3\), so the index-one coefficient after negation has magnitude \(2s\binom{2k-2}{k-1}\).
The fixed-window argument gives this same index in the positive-gap branch under the stated bounded-integral premise, and permits a varying first index in the gap-failure branch.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Specialization check](#specialization-check) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Growth statement](../../claims/Yin_C_G0147_v129.md#growth) | Absolute constants, degree and measure bounds, individual first discrepancy and excluded majorants. |
| [Finding](#finding) | [Quartic fiber](../../claims/Yin_C_G0147_v129.md#fiber) | Fixed parameter, degree and reciprocity, projective height, winding and torsion-ratio exclusions, all powers. |
| [Finding](#finding) | [Cyclotomic input](../../claims/Yin_C_G0147_v129.md#input) | Trace sign, covariance, odd orders, degree, two-adic exclusion of a common root and polynomial delay. |
| [Finding](#finding) | [Individual factor](../../claims/Yin_C_G0147_v129.md#factor) | First two coefficients, negation, factor count with multiplicities and separate fixed-window alternatives. |
| [Finding](#finding) | [Window criterion](../../claims/Yin_C_G0147_v118.md#coefficient) | Difference between an index-one assertion and a first-index assertion under gap failure. |
| [Finding](#finding) | [Relative height](../literature/AM16/Yin_U002.md#am16-u002) | Rank one, fixed exponent parameter one, nontorsion roots and uniformity over finite abelian bases. |
| [Finding](#finding) | [Coprime pair](../../claims/Yin_C_G0345_v328.md#example) | Divisor multiplicities, first Fourier coefficient and logarithmic covariance bound. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Use only at modulus one for availability of the odd prime list. |
| [Finding](#finding) | [Voutier's bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for logarithmic Mahler measure of each individual factor at its actual degree. |
| [Specialization check](#specialization-check) | [Quartic fiber](../../claims/Yin_C_G0147_v129.md#fiber) | Independent two-sided Rouché count, multiplicities at the boundary, improved nonreciprocal degree bound and exclusion of torsion ratios. |
| [Specialization check](#specialization-check) | [Relative height](../literature/AM16/Yin_U002.md#am16-u002) | Uniform rank-one estimate over the varying cyclotomic base at relative degree at most \(2Ds!\). |
| [Specialization check](#specialization-check) | [Cyclotomic input](../../claims/Yin_C_G0147_v129.md#input) | Coprimality in the actual specialization through the power-of-two common-zero condition and reduction at two. |
| [Specialization check](#specialization-check) | [Individual factor](../../claims/Yin_C_G0147_v129.md#factor) | Index-one discrepancy after negation and the first-index distinction between the two fixed-window branches. |
