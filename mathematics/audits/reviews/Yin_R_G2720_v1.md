---
author: Yin
---

# Independent review of the volume criterion for short integral recurrences

<a id="finding"></a>
## Equivalence along each sequence

At 2026-12-29T18:11 UTC I found the full statement and proof of [C986 v2](../../claims/Yin_C_G0986_v2.md#statement) valid at SHA-256 FF7D32D04B15DDE1A24A0583158B9E36F6C80B56E2746F15C1D9DE219D9A18D3.
I was the isolated reviewing agent for Yin and took no part in developing the argument.
I formed and reported my initial findings from the fixed text and the relevant mathematical inputs before consulting assessment decisions and earlier source checks.
I received no development discussion or author defense.
The proof establishes the equivalence and its stated consequences for the indicated sequences.
It leaves both requirements in condition 4 open in general and gives no Task completion finding.

### Expansion and slopes

The two unit end coefficients make the initial \(d\) entries integral coordinates at every length \(N\ge d\).
In these coordinates the norm matrix is \(A=VV^\top\), positive definite even at \(N=d\), where \(A=I\).
For the next column \(v_N\), factoring out \(A^{1/2}\) gives the determinant ratio \(1+v_N^\top A^{-1}v_N\).
By Cauchy–Schwarz the second term is the maximum squared evaluation on the unit ball.
Dropping the first observation from a window preserves the next evaluation without increasing the denominator.
The remaining denominator is positive by unique extension.

Extension preserves the lattice coordinates and cannot shorten any vector, so the largest exterior norm is its determinant in absolute value, \(e^{\rho_N}\).
Dropping the first entry then contracts every exterior power.
The real expanding subspace of the shift includes both roots of each nonreal expanding pair, giving determinant modulus \(e^\mu\) there.
These two comparisons give \(\mu\le E(T)\le\rho_N\) in the length-\(N\) metric.
Irreducibility in characteristic zero ensures distinct roots, and the evaluation Gram determinant includes the full factor \(\delta^d\).
Bounding the squared row norms of the evaluation matrix gives the upper bound in (1).
Thus the averages \(g_N/(N-d)\) tend to \(\mu\) for each fixed polynomial, forcing the same limit for the nonincreasing increments.

Each proper nonzero rational filtration vertex has crossing rank at least one, since the shift has irreducible characteristic polynomial.
The simultaneous jump bound therefore controls the full spread without a normality hypothesis.
In the weighted average, at most \(d-k\) dimensions contribute to \(h_N-\lambda_-\) and at most \(d-l\) contribute to \(\lambda_+-h_N\).
A single factor gives \(k=l=d\) and equality of both slopes with the mean.

### Changes of length

For each contraction the kernel on the span of \(X\) after orthogonal projection is the preimage there of the span of the preceding images.
Both the contraction and that span are rational in lattice coordinates, so \(Y\) is primitive in \(X\) and spans this real kernel.
Subtracting the log covolume of \(Y\) from that of \(X\) bounds the quotient log covolume by \((k-\operatorname{rank}Y)\lambda_-\).
The induced map contracts the quotient norm by using the orthogonal representative of each class.
Its image has full rank in the new quotient and finite index, so passing to the whole quotient decreases the log covolume by the logarithm of that index.
This also covers a zero increment.
The quotient ranks and log covolumes add to those of the target when the images span it.

For consecutive translates, a failure of dimension growth makes the sum so far invariant under the generating shift.
Thus \(d-k+1\) windows suffice and the shortest permitted target length is \(d\) at \(N=2d-k\).
For a primitive rank-\(r\) sublattice of log covolume \(y\), its annihilator in the dual has log covolume \(y-g_N\) and rank \(d-r\).
The correspondence is bijective by extending primitive bases, so the lower polygon reverses order and negates slopes.
Adjoints of the restrictions are contractions with matrices \((T^\top)^i\) in dual bases.
Only the generator \(T^\top\) needs to act irreducibly.
Starting at rank \(l\) gives the bound \(-h_{N+d-l}\le-\lambda_+\) for every \(N\ge d\).

### Counts and quantifiers

Translating the side-\(B\) cube in the span gives mean count \(B^d e^{-g_N}\).
Differences from one point of a translate attaining at least the mean are distinct and have norm at most \(\sqrt d B\).
Including the origin gives the positive part in (4).
For \(s>0\) each point in the ball contributes at least \(e^{-\pi d B^2/s^2}\) to the Gaussian mass.
The determinant comparison on the \(d\)-dimensional span applies at every \(0<\gamma\le e^{\lambda_-}\), including equality.
With \(s^2=\sqrt{2\pi}B\gamma\), applying \(\log(1+x)\le x\) gives two equal terms \(\sqrt{\pi/2}\,B/\gamma\).
With \(s=B\), use \(1+x^2\le2\max(1,x)^2\) and take \(\gamma=e^{\lambda_-}\).
The positive part is 1-Lipschitz, so (2) bounds the resulting loss by \(\rho_N+\pi+\tfrac12\log 2\).

For \(N/d\to\infty\), put \(M=N-d+1\).
Eventually (3) and monotonicity give \(\lambda_-\ge h_M\), and \(M/d\to\infty\).
At \(B=R\sqrt{N/\delta}\) one has \(B e^{-h_M}=R\sqrt{N/M}\,e^{-H_M}\), which tends to zero under condition 3 for each fixed \(R>0\).
This proves condition 2, which specializes to condition 1.

Conversely the lower bound at radius parameter 8 is \(\max(0,\log 8-H_N)\) per degree.
If \(\mu\to0\) on a subsequence, the smaller of the two integer parts in the proposed choice of \(N/d\) diverges and gives \(H_N\le1\), leaving a positive lower bound.
If the eventual fixed-multiple bound fails, for successive integers \(K\to\infty\) one can choose later indices with \(d\ge K^2\) and \(H_{Kd}<-K\).
Both choices respect the cap and extend to the full sequence with \(N=d\lfloor\sqrt d\rfloor\) elsewhere.
Each contradicts condition 1.
For every fixed \(j\ge2\), the same diagonal selection gives \(H_{jd}\le H_{Kd}+\tfrac12\log(K/j)\to-\infty\) once \(K\ge j\).
This proves the stated common subsequence consequence when the count fails and \(\mu\) stays bounded below by a positive constant.

Under condition 4 the eventual positive lower bound for \(\mu\) makes the linear growth in \(N/d-K\) dominate the logarithmic loss for every \(N/d\to\infty\).
Finally \(e^{2H_{Kd}}=\delta G_{Kd}^{1/d}/(Kd)\), and \(G_{Kd}\ge1\) proves the automatic case.

### Inputs and source evidence

The selected decisions for C986 v1, C209 v1 and C926 v1, v5 and v8 all cover the uses below.
I checked the finite evaluation estimate directly, independently of any fixed-symbol determinant limit.
For the jump bound I checked that the unique selection of all positive crossings gives the integral rank-one component of the largest weight increase, unchanged under orthogonal lifts.
For the Gaussian bound I checked that stationarity of the penalized objective forces full span on the maximizing image, where the shifted covariance comparison and integration apply.
Scaling the lattice by \(1/\gamma\) then bounds the mass at \(W=s^2I\) by \((1+s^2/\gamma^2)^{d/2}\).

I found the source evidence adequate for these uses.
I reused the passage checks in [R2719](Yin_R_G2719_v1.md#finding) for Fukshansky, §1.3, pp. 10–11, and [R2462](Yin_R_G2462_v1.md#finding) for Grayson, §1, and Taylor, Theorem 5.2.
The checks in [R1584](Yin_R_G1584_v1.md#finding) and [R1605](Yin_R_G1605_v1.md#finding) cover the Gaussian conventions and shifted covariance in RS17, pp. 1 and 3–5, and the density and optimization arguments in LRR26 v2, pp. 11–15.
I did not reread the original publications or review unrelated results in the input files.
No pending premise enters the equivalence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G0986_v2.md#statement) | All four conditions on each sequence, the fixed multiple, automatic case and common subsequence. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | All lengths in (1), norm change, real expanding subspace and limit at fixed polynomial. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_G0986_v2.md#spread) | Integral shift, crossing ranks and both weighted extremes in (2). |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0986_v2.md#restriction) | Quotient contractions, saturation, spanning, dual polygon and both endpoint domains in (3). |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0986_v2.md#bounds) | Every positive radius and permitted scale in (4), the alternative bound and additive error. |
| [Finding](#finding) | [Implications](../../claims/Yin_C_G0986_v2.md#equivalence) | Shortened length, fixed radii, capped choices, extensions and diagonal subsequence, eventual linear growth. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Polynomial hypotheses, initial coordinates, energy, measure, discriminant, covolume and translated cube. |
| [Finding](#finding) | [Evaluation estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with all roots and the absolute discriminant from the squared Vandermonde modulus. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0917_v156.md#fiber) | Fundamental cell average and distinct differences only. |
| [Finding](#finding) | [Expansion and jumps](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norms and (1) for an arbitrary integral automorphism. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, log volume sign, quotient metric and duality. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous crossing ranks, integral component and orthogonal compression. |
| [Finding](#finding) | [Gaussian mass](../../claims/Yin_C_G0926_v5.md#gaussians) | Width and exponent in the real span. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0926_v5.md#slope) | Sublattice normalization and identification of the matrix Gaussian at scalar shape. |
| [Finding](#finding) | [Shifted covariance](../../claims/Yin_C_G0926_v5.md#duality) | Scalar duality and covariance comparison on the support. |
| [Finding](#finding) | [Gaussian optimization](../../claims/Yin_C_G0926_v5.md#optimization) | Semicontinuity and the density on the maximizing image. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | Inequality (B) at every positive scalar shape and admissible lower slope bound. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Penalized maximum, support, integration and scaling for the upper estimate. |
| [Finding](#finding) | [Volume attribution](../literature/Fuk19/readme.md#edition) | Theorems 1.3.1–1.3.2 and the passage check recorded in R2719. |
| [Finding](#finding) | [Slope conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Sign, primitive quotients and distinction from the isometry case. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 and primitive minima. |
| [Finding](#finding) | [R2719](Yin_R_G2719_v1.md#finding) | Recorded source check for the translated cube argument. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | Recorded source checks for the canonical filtration and common basis of two flags. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Recorded checks of the Gaussian conventions, shifted covariance and density. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | Recorded source checks for the determinant comparison on the maximizing image. |
