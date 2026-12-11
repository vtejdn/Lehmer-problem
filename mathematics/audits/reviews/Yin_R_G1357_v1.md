---
author: Yin
---

# Review of short trace rank under a positive radial share

On 2026-12-11 at 02:43 UTC, a separate agent reviewed the three fixed sections of G0147 v104 for Yin.
The reviewer took no part in developing the proof and used the fixed text and its cited mathematical interfaces without development notes, author explanations or earlier findings on v104.

<a id="finding"></a>
## A radial share forces affine independence within boundedly many classes

The exterior logarithmic shares are positive and sum to one, counting each root with multiplicity.
Thus the list of pairs \((j,e)\) used for coloring has at most \(W/\sigma\) entries, uniformly in the degree.
For given rates \(b,b'\) with \(b'\ge\sigma\), the possible \(q\) with \(|pb-qb'|<1\) lie in an interval of length at most \(2/\sigma\).
This bounds the number of colors independently of \(\eta\).
Within one color the exponent arguments of two large moduli in different columns differ by at least \(1/x\), which is also a lower bound on their radial separation since the arguments are nonnegative.
Cutting the interval of length \(\epsilon/2\) into at most \(1+W/\sigma\) gaps leaves a midpoint at a uniform positive distance from all rates, including rates outside the interval.
The maximum rate \(EA\) belongs to the list, and a rate from a smaller exponent is at most \(EA-A\le EA-a\).
All the selected upper rates in the distinguished column therefore carry the same nonzero row coefficient \(c_E\).

In an affine relation on the short columns, the parent \(U_m\) cancels because the scalar coefficients sum to zero.
For each \(n>0\), the reflected power sum is \(-2n\) times the corresponding Fourier coefficient of the centered log.
The reflected linear-factor formula handles unit-modulus bases by its integrable Fourier series, and signed numerator and denominator powers enter linearly.
At a smaller exterior root, the power and its reflection have the same argument and their moduli differ by \(2\sinh(neps_j/x)\).
Summing the bound \(2t e^t\) against \(|c_e|\), using \(\sum_j s_j=1\) and \(p/x\le v\), costs at most \(2nvW e^{nua/16}\) per column.
Removing the reflected large roots costs at most \(W/\sigma\) there.
This proves (2) with no restriction on the number of smaller roots or on the size of the common cyclotomic correction.

The elementary periodic sieve makes \(r/x\to0\) uniformly since \(r\le\pi(vx)\).
For each target \(z\) and each fixed pair \((j,e)\) outside its column, different primes give a sequence of radii with spacing at least \(\sigma/x\).
In a radius interval of length \(2t\) this permits at most \(1+2tx/\sigma\) points, and coloring gives the separate lower bound \(1/x\) at the nearest point.
Hence a group of size \(l\) contributes at least \(l!(c/x)^l\) to the product of complex distances, also for arbitrary arguments of its bases.
The finitely many omitted points from the target column have fixed positive radial separation from \(z\).
With boundedly many groups the logarithmic loss is \(o(x)\), since \(s\log(C/s)\to0\) as \(s\downarrow0\) for \(s=l/x\).
This proves the claimed resultant bound with multiplicities.
In the bounded-dimensional quotient by \(D_1\), multiplication by \(D_2\) has norm at most \(\exp(O(d_2+1))\) by factoring \(D_2\) into bounded-root linear factors.
Its determinant counts values at the target roots with algebraic multiplicities, and the adjugate bounds its inverse by \(\exp(o(x))\).
Applying that inverse to the constant class and multiplying the representative by \(D_2\) gives the two congruences, degree \(<h+d_2=o(x)+O(1)\), and coefficient length \(\exp(o(x))\).
Coincident target roots present no division by their mutual distances.

Filtering uses (2) only at \(n,\ldots,n+\deg L\), so taking \(N=\lceil ux\rceil-1-\deg L-(h-1)\) keeps even the last required index strictly below \(ux\).
After removing the common scalar of modulus at least one, the target sum has unit weights, repeated according to multiplicity.
Its backwards sequence from index \(N+h-1\) has value \(h\) at backwards index \(N+h-1\).
If the initial \(h\) terms have modulus at most \(B\), multiplying the generating function by \(\prod_i(1-t/z_i)\) gives a numerator of degree \(<h\) with coefficients at most \(2^hB\).
Each reciprocal-denominator coefficient of degree \(l\) is at most \(\binom{l+h-1}{h-1}R^{-l}\) in modulus.
In recovering \(h\) every such \(l\) is at least \(N\), so \(B\gg_h R^N/(1+N)^{h-1}\), independent of all arguments and collisions.
The logarithmic growth rate of this lower bound is at least \(u^2(EA-\epsilon)x-o(x)\), strictly above both exponents on the right of (4) by fixed margins.
Thus no real affine relation exists in a color.
The largest color contains at least \(|\mathcal S|/C\) columns, and its affine independence implies ordinary rank at least \(|\mathcal S|/C-1\), also over \(\mathbb Q\) for the integer trace matrix.

In the inverse bound \(x\gg_v X^\delta\) makes condition (1) automatic for \(K\le X^\beta\) and \(\eta=au^2/2\).
The strict prime-count threshold supplies the integer rank required by v100, giving the coefficient \((\delta-\beta)^2/(4Wv)\).
The unrotated argument there uses rank to supply a first nonzero coefficient below every prime, where the Euler congruences give a coefficient of modulus at least one.
That proof does not need angular separation of distinct roots, including in the present case of coincident powered bases.
The uniform sublinear rank conclusion of v100, together with the color bound, gives \(o(\log X)\) small prime outputs per eligible parent when \(\log(1+Y_1)=o((\log X)^2)\).
Every exceptional index outside the smooth set has a representation \(mp\) with \(m\le vX^{1-\delta}\) and \(p\) in the required rescaled interval.
Counting representations therefore bounds the number of those indices by \(O(X^{1-\delta}\log X)\).
The fixed-parameter smooth-number count for the remaining indices gives the stated upper density by taking \(\delta\downarrow\beta\), with the Dickman limit at infinity giving zero at \(\beta=0\).
This uses the smooth-number count from v95 independently of its original polynomial bound on \(Y_1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Radial coloring and rank](../../claims/Yin_C_G0147_v104.md#rank) | Number of rates, bounded coloring, modulus separation, the top exponent and uniformity in the degrees and the correction. |
| [Finding](#finding) | [Power-sum filter](../../claims/Yin_C_G0147_v104.md#filter) | Cancellation of the parent, small-root reflection loss, product spacing, repeated target bases, quotient inverse, backwards power sums and admissible shift indices. |
| [Finding](#finding) | [Inverse cost and density](../../claims/Yin_C_G0147_v104.md#cost) | Rank threshold, quadratic inverse bound, sublinear prime count, smooth decomposition and endpoint \(\beta=0\). |
| [Finding](#finding) | [Integer short trace matrix](../../claims/Yin_C_G0147_v100.md#jets) | Common-parent columns, the rank-supplied first coefficient, unrotated inequality and both rank consequences in the prescribed range. |
| [Finding](#finding) | [Reflected linear factors](../../claims/Yin_C_G0917_v5.md#coefficient) | Positive Fourier coefficient of a single reflected logarithm, valid at circle roots and additive for signed products. |
| [Finding](#finding) | [Smooth-number window](../../claims/Yin_C_G0147_v95.md#conditioned) | Fixed-parameter smooth fraction between scaled endpoints and the Dickman limit, after the new count of nonsmooth small indices. |
