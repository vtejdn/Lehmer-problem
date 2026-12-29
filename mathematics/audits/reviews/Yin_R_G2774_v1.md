---
author: Yin
---

# Independent review of the Mahler measure contributed by joins

<a id="finding"></a>
## The lower bound and the inner zero count hold

At 2026-12-29T22:32 UTC an isolated agent for Yin reviewed the complete mathematical text of [C989 v3](../../claims/Yin_C_G0989_v3.md#statement) before assessment, at SHA-256 `4DFFC70B5BF4BC4AB18D066374E4DE785569361814FC62A4D6905B89237CB57B`.
The reviewer had no part in development and reported initial findings from v3 before consulting the inputs, prior assessments or reviews.
The reviewer then checked the v2 argument, its [selected decision](../../claims/Yin_C_G0989_v2.md#decision-endpoints), the cited source units and the scope of [R2772](Yin_R_G2772_v1.md#finding).
The v2 mathematical text through the last proof line agrees with the revision identified there.

### Endpoint reduction

All allowed signs and lengths in v3 satisfy the v2 hypotheses, including unchanged diagonals at joins and two distinct ends for a block of length two.
In v2 the internal off-diagonal product gives the positive second term in the continuant recurrence.
Alternation yields \(q_k=u_k-h_ku_{k-1}\), and restoring the last entry adds \(h_mq_{m-1}\), giving \(tu_{m-1}\).
The corner cofactors give \(1,(-1)^{m-1}\) in upper and lower inverse positions, respectively, and the diagonal numerators are \(u_{m-1}+h_j u_{m-2}\) at both ends.
For \(|t|\ge2\) successive absolute values of the \(u_j\) increase by at least one.
Both rows therefore have nonzero left coefficients and absolute sum at most one, so the smaller left input at the first maximizing block forces both outputs strictly below the maximum.

Substitution of \(t=z+z^{-1}\) gives the unjoined polynomial factor \((1+z^2)(1-z^{2m})/(1-z^2)\) for each block.
It is a unit on the open disk, and \(1/u_{m-1}=p_m\), \(u_{m-2}/u_{m-1}=r_m\) away from zero there.
Eliminating opposite blocks in the displayed rectangular determinant calculation gives \(I-GB\) in the endpoint coordinates.
All factors extend to zero with the prescribed normalization.
The limiting matrix splits into two singletons and disjoint join pairs.
Their determinants give (7), with leading coefficients of absolute value \(2,2,3\) for the quartic, cubic and quadratic numerators respectively.

### Control uniform in the number of blocks

On the fixed compact set the denominator of \(p_m\) has modulus at least \(1-q^4\).
The fixed factor \(q^{-1}\) absorbs the loss of one power in \(p_m\), and \(|r_m-z|=|z|^m|p_m|\).
The join matrix has at most one signed entry per row and column, and the inverse limiting pair matrices come from finitely many continuous matrix functions on the compact set.
In the product of absolute row sums bounding \(|F|\), each block contributes at most \((1+C_Kq^m)^2\) even when many blocks are short.

Removing the finite set of possible poles leaves connected paths from zero to the annulus.
Since \(F(0)=1\), every zero has finite order and the logarithmic singularities are locally integrable in area and on circles.
At each center where \(V\) is finite, integrating the centered Jensen inequality with weight \(2s\,ds/a^2\) over \(0<s<a\) bounds the area mean on a disk of radius \(a\) in \(K\).
Starting at zero gives mean at most \(B_0\) on the first disk.
A point in a chain disk with value at most its mean lies within \(2\rho\) of the next center.
Its \(3\rho\) disk lies within the chosen neighborhood and covers the next \(\rho\) disk, so nonnegativity bounds the next mean by nine times the preceding mean.
The finite cover and chains depend only on the annulus and the possible poles, which proves (9) with uniform constants.

For a polynomial with leading coefficient \(a\), the logarithmic mean at radius \(s\) is \(\log|a|+\sum_\alpha\log\max(s,|\alpha|)\) with multiplicity.
This proves the loss bound for \(D\) and monotonicity for \(P\), including circles through zeros.
Normalized area averaging is valid by local integrability and costs only the fixed reciprocal area.
After division by \(r-1\), the error from lengths exceeding \(M\) is at most \(2C_\epsilon q_\epsilon^M\).
Taking the sequence limit inferior at fixed \(M,\epsilon\) removes the error from the vanishing proportion of shorter blocks, after which \(M\) can grow and \(\epsilon\) decrease.
Conversely, writing \(L=\log 2\) and fixing \(\epsilon=L/4\), the condition \(m(P)<L/4\) forces \(C_\epsilon\sum q_\epsilon^{m_i}>(3r-4)L/4\ge rL/4\).
The cutoff argument gives a common positive proportion even for \(r=2\).

### Zeros inside radius \(9/10\)

For positive joins the equal-sign quadratic has conjugate roots of modulus \(1/\sqrt2\), with the remaining linear root on the unit circle.
For opposite signs both roots in \(z^2\) have modulus \(1/\sqrt2\), giving four interior roots and the lower bound \(2(0.9-0.85)^4=1/80000\).
For negative joins the opposite-sign polynomial has two interior roots of modulus \(1/\sqrt3\).
For equal signs the imaginary part of either discriminant square root has absolute value \(\sqrt{(\sqrt{41}+5)/2}>2.38\).
The two root moduli in each factor are therefore below \(0.6\) and above \(1.2\), respectively.
The other three boundary lower bounds also exceed \(10^{-5}\).

With \(R=9/10\), direct powering gives \(R^{255}<10^{-11}\), hence \(|p_m|<2\cdot10^{-11}\) throughout the stated length range.
The row error is at most \(R(1+R^m)|p_m|/(1-R^2)\), so multiplying by the stated inverse bound gives norm below \(8\cdot10^{-4}\).
Every interpolating matrix is invertible on the circle.
At each parameter the determinant has a positive minimum modulus there, giving the strict local comparison with nearby determinants.
The count with multiplicity is constant along the interval and the unjoined factor contributes no interior zeros.
Since \(P(0)=1\), each counted zero contributes \(-\log|z|>\log(10/9)\).
A real trace of modulus below two would force \(|z|=1\), so v2 excludes every real trace for these zeros.

### Source evidence and limits

The cited source units suffice for the total measure formula, the centered Jensen inequality on translated disks and the strict disk form of Rouché's theorem.
The Jensen application uses Hayman's centered corollary (1.2), which avoids the defective electronic theorem display identified in the unit.
The reviewer accepted these inputs at their recorded scope without reopening the original editions or auditing their proofs anew.
The block elimination and numerical estimates are direct calculations in the argument.
No unresolved mathematical premise or substantive attribution gap was found.
The strategy and Task links supply background only.
This review covers neither the development history nor a gap theorem for arbitrary mixtures of lengths, altered endpoints or the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0989_v3.md#origin) | Real trace exclusion, separated endpoints and the normalized quotient. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0989_v3.md#statement) | All finite chains with at least two blocks, lengths at least two, independent signs, (1)–(4) and all sequence and trace consequences. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_G0989_v3.md#determinant) | Block factors, endpoint signs, holomorphy, (5)–(7) and each leading coefficient. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0989_v3.md#loss) | Uniform row estimates, exceptional set, Jensen disks, chain propagation and (8)–(9). |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0989_v3.md#measure) | Area normalization, radius losses, order of limits and absolute short-block constants. |
| [Finding](#finding) | [Circle](../../claims/Yin_C_G0989_v3.md#circle) | All four root counts, strict boundary and perturbation estimates for lengths at least 256, and constancy with multiplicity. |
| [Finding](#finding) | [Earlier question](../../claims/Yin_C_G0989_v2.md#origin) | Comparison of the exceptional real trace question with the nonreal case. |
| [Finding](#finding) | [Path family](../../claims/Yin_C_G0989_v2.md#statement) | Identical diagonal, signs and trace map with a narrower block count in v3. |
| [Finding](#finding) | [Block inverse](../../claims/Yin_C_G0989_v2.md#endpoints) | Recurrence, both diagonal minors and corner signs for all admissible lengths. |
| [Finding](#finding) | [Spectral exclusion](../../claims/Yin_C_G0989_v2.md#maximum) | Endpoint maximum and strict bound for the complex spectrum, including the boundary. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, leading term, radial root formula and integrable boundary zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula at nonzero function values including logarithmically integrable boundary zeros. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity convention of Theorem 7.43. |
