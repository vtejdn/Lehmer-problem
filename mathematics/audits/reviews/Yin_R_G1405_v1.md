---
author: Yin
---

# Review of sparse cyclotomic multiples of a Pisot return factor

<a id="finding"></a>
## The common divisor, the trace error and the two obstructions

At 2026-12-11 07:36 UTC an agent for Yin independently reviewed the complete proposed G0147 v151 and its mathematical dependencies at their stated interfaces.
The reviewer received the candidate and its assigned scope, without development discussion, author explanations or a prior review of this candidate, and took no part in the proof development.
The common-divisor estimate, the prime-power trace estimate and both obstruction examples hold with the stated quantifiers.

The circle count leaves one simple real reciprocal pair off the circle and simple positively oriented circle roots when \(P\ne1\).
In particular \(C\) is squarefree even when some \(D_i\) has repeated factors, and \(P\) contributes no torsion zeros to \(H_i\).
Thus \(M(H_i)=|r|>1\), so the fixed-support gap and the sum of the ordered coefficient bounds give the required uniform separation and supremum bounds on these actual multiples.
The full torsion divisor of \(H_1\) is \(D_1\) with all its multiplicities.
The normalized rotated binomials have the absolute logarithmic integral of \(1-z\) by invariance of probability Haar measure.
Combining this with \(\int\log|H_1|=\log|r|\) and the supremum estimate bounds the absolute logarithmic integral of \(P\).

In the circle mass estimate the denominator \(|r+r^{-1}|-2\) stays positive uniformly by the sparse-multiple gap.
The residual two kernels are uniformly bounded and the positive-real-part kernel sum gives the asserted positive logarithmic integral for \(1-Y\).
At a torsion zero of \(C\), the sum \(\sum_i|H_i(\zeta)|^2\) vanishes precisely when all the \(D_i\) vanish.
Every \(H_i\) vanishes on \(P\), so the multiplier cancels the off-circle poles as well as the circle poles on \(P\).
The remaining simple poles have strictly positive weights on exactly the roots of \(C/B\).
The denominator of \(Y\) has unit constant coefficient.
After subtraction of the surviving kernels the remainder has poles only at zero and infinity, and comparison past its finite Laurent tail gives integral moments.
Periodicity extends the integrality to the full group even when the starting index grows.
With the normalized discrete transform the sum of the absolute Fourier coefficients is twice the sum of the surviving weights, bounded by \(2W\sum_i\|H_i\|_\infty^2\).
The support theorem therefore yields the full normalized divisor \(C/B\), including the empty support case.

Jensen gives the mean of \(\log|1-Y|\) as \(\log 2+\log\theta-\log|r|\), which supplies the lower bound needed for its absolute integral.
The factors of \(F\) now give the stated estimate for \(f\).
On the circle each return satisfies \(|Q/f|\le2\) and its monicity gives \(\int\log|Q/f|\ge-\log\Theta\).
This proves the transfer to both signs at every delay with the original \(B\).
The triangle inequality and \(\|\log|f|\|_1\le2\int\log^+|f|\) prove the converse.
Under a bound on the absolute logarithmic integral of \(B\), the boundary and first-coefficient consequences of v149 use these all-delay estimates directly.
The all-circle case uses the separate cofactor theorem with \(1-(z^{h-1}f)(0)\le1+\Theta\).
For the prescribed-order example, squarefreeness allows one copy of each primitive orbit, and Möbius inversion costs at most \(2^{\omega(q)}\) binomials per orbit, including \(q=1\).
For \(D_1=z^p-1\) the available orders are precisely \(1,p\).

For the union of root groups, rationality allows the entire primitive orbit of each order to be assigned once, including orders shared by several groups.
At \(p^a\) the contributing absolute Ramanujan sums consist of the totients up to \(p^{\min(a,v_p(j))}\), including the order one, and at most one more term of size \(p^{v_p(j)}\).
The product over primes is bounded by \(2^{\omega(N)}\gcd(N,j)\), also for \(N=1\).
Each of the \(k\) groups therefore contributes at most \(2^t j\).
The circle Fourier coefficient at mode \(j\) of the logarithmic difference is \(-(T_j(Q)-u_j(Q)-T_j(B))/(2j)\) since any exterior root is real.
The fixed finite cofactor list contributes uniformly bounded traces on the indicated progression tails.
Smyth's lower bound for the seed makes the exponential difference dominate the linear error uniformly.
For \(m=g-1\ge1\), equality of the two traces gives \(x^2-x^{-2}\le x-x^{-1}+3C'm\), where \(x=|\lambda|^m\), for either sign of \(\lambda\).
Consequently \(x^2=O(g)\), and the uniform upper bound on \(|\lambda|\) controls \(u_{2g}\) and \(u_g\) by \(O(g)\).
Together with the all-circle and \(g=1\) cases this bounds the first coefficient, whose modulus is \(|T_{2g}-T_g|/g\) by the formal logarithm of the reversed linear factors.

For the squarefree product of distinct primes, each \(\Phi_p\) contributes \(-1\) at trace index one, which forces the stated \(m/2\) lower bound.
For the power of two, the factors \(1+z^{2^e}=\Phi_{2^{e+1}}(z)\) are distinct and each divides \(z^{2^n}-1\).
At each point outside their finite zero sets, interpolation between the first and fourth moments of the random signed sum gives the lower bound by its quadratic mean divided by \(\sqrt3\).
Integration is justified by the finite sign space and integrability of every summand.
Haar invariance gives the same positive absolute logarithmic integral for every factor, so some sign choice has the asserted \(\sqrt n\) lower bound.
Splitting this sum into its two unsigned subproducts gives the factor \(1/2\) by the triangle inequality.
Both constructions establish examples of cyclotomic divisors of a binomial.
Their occurrence as the common divisor of an actual Pisot return remains open here.
The review checks the established inputs at their stated hypotheses and normalization conventions without a new audit of the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common cyclotomic zeros](../../claims/Yin_C_G0147_v151.md#hidden) | Full statement and proof for the common divisor, complete visible divisor, all delays, converse, all-circle comparison and prescribed-order examples. |
| [Finding](#finding) | [Prime towers](../../claims/Yin_C_G0147_v151.md#prime-towers) | Assignment of primitive orbits, prime-power Ramanujan sums, trace bounds, uniform seed doubling and first-coefficient bounds for returns and progression minima. |
| [Finding](#finding) | [Arbitrary subproducts](../../claims/Yin_C_G0147_v151.md#obstruction) | Distinct-prime trace example, fourth-moment inequality, squarefree power-of-two construction and limitation to divisors of a binomial. |
| [Finding](#finding) | [Sparse-factor boundary conclusions](../../claims/Yin_C_G0147_v149.md#boundary) | Consequences of uniform absolute logarithmic integrals for the seed, returns and the progression minima. |
| [Finding](#finding) | [Circle mass](../../claims/Yin_C_G0147_v149.md#mass) | Uniform total residue mass and positive logarithmic integral after the exterior root is separated from the unit circle. |
| [Finding](#finding) | [Filtered Laurent series](../../claims/Yin_C_G0147_v149.md#filter) | Unit denominator, Laurent remainder, periodic integral moments and Fourier mass on the surviving roots. |
| [Finding](#finding) | [Finite cyclic Fourier support](../../claims/Yin_C_G0147_v149.md#support) | Signed unrotated group representation for full Fourier support, including empty support, and its logarithmic consequence. |
| [Finding](#finding) | [Return root count](../../claims/Yin_C_G0147_v147.md#weights) | Squarefreeness, real reciprocal pair, radius bound, torsion-free irreducible factor and positivity for both signs. |
| [Finding](#finding) | [Full torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Complete multiplicities of the correcting product and term-count bound for rotated binomials of arbitrary orders. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for an integer sparse multiple of positive logarithmic Mahler measure, independent of the degree. |
| [Finding](#finding) | [Ordered support bound](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 summed over all nonzero terms using multiplicative Mahler measure. |
| [Finding](#finding) | [All-circle returns](../../claims/Yin_C_G0147_v142.md#return) | Applicable sign, norm dependence and cyclotomic multiple of bounded coefficient length. |
| [Finding](#finding) | [Fourier identity for linear factors](../../claims/Yin_C_G0147_v145.md#regular-fourier) | Probability Haar normalization, integrable boundary zeros and reflection of the unique real exterior root. |
| [Finding](#finding) | [Universal finite cofactor list](../../claims/Yin_C_G0147_v141.md#progression) | Uniform degree bound for the cyclotomic cofactor on sufficiently large delays of the selected progression. |
| [Finding](#finding) | [Smyth's nonreciprocal gap](../literature/Smy71/Yin_U001.md#smy71-u001) | Uniform gap above one for the positive Pisot root of the nonreciprocal minimum. |
