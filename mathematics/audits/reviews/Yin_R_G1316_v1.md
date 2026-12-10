---
author: Yin
---

# Review of the sharp padding degrees for multinacci Salem inputs

At 2026-12-10T22:47 UTC I inspected the four sections of the G0147 version 63 candidate fixed for this review.
I did not participate in developing these constructions or padding estimates and received the fixed candidate with its review scope, without its development dialogue, an author explanation or an earlier finding.
I previously worked on the general fixed-seed torsion bound and reviewed the finite-order characterization cited for comparison.
Here I checked the application of each interface to the present specific family and independently computed its pole and coefficient contributions.

<a id="finding"></a>
## Both padding thresholds hold with their respective quantifiers

The signed shift has \(N\) simple unit-modulus eigenvalues and is orthogonal in the standard metric.
For a rank-one update the partial fraction of its determinant ratio at \(w\) has residue \(-v^*P_wu\).
Invariance of a positive real Gram matrix makes its complexification commute with the signed shift, so the available weights in the simple orthonormal eigenbasis are exactly positive scalars equal at each conjugate pair.
The operator norm of \(uv^*\) is the product of the weighted norm of \(u\) and the dual weighted norm of \(v\).
Their Cauchy–Schwarz lower bound is approached simultaneously on all coordinates: increase the weight where \(u_w=0\) and decrease it where \(v_w=0\), with neutral weights at simultaneous zeros.
The residues then give the displayed mean absolute value, including the possibility that the infimum is zero.

For \(D=p+1\) the nonreciprocal multinacci polynomial has its sole exterior root in \((1,2)\) and \((2-\theta_D)\theta_D^D=1\).
The fixed-seed bound limits every torsion order to \(32D^2\), with simple torsion roots eventually for the individual seed.
Thus \(X^n=1\) at every possible torsion root in the specified progression.
Direct reversal gives \(f+f^*=-2(X+\cdots+X^p)\), so the removed factor is exactly \(\Phi_p\).
The quotient degree is \(n+p+1-(p-1)=n+2\).
The sign change from \(\theta_D\) to two, together with the single exterior root from the fixed-seed theorem, puts \(\lambda_n\) strictly between these endpoints for the stated large \(n\).
Its unique largest conjugate forces multiplicity one in the full list of powered conjugates at that maximal power, hence throughout the list.
These facts justify first fixing \(p\), then selecting a sufficiently large multiple \(n\) as \(p\) grows.

For padding degree \(b<p-2\), evaluation on either signed grid leaves the displayed fixed rational function.
At each primitive \(p\)-th root \(\xi\), \(f(\xi)=\xi-1\), and the factor \(\epsilon\xi^{-2-b}-1\) is nonzero for both signs.
The cyclotomic multiplier of degree less than \(p-1\) cannot vanish there.
The pole never meets the grid, and its nearest possible nonzero separation is at least \(1/(2pN)\) in turns.
Within each fixed pole neighborhood the modulus is comparable to inverse distance on both sides; sampling each side at spacing \(1/N\) gives an upper and a lower harmonic sum of order \(\log N\) after normalization.
The possible multipliers form a finite set for fixed \(p\), which suffices for uniformity at fixed \(p\).
At \(b=p-2,\epsilon=1\) the grid instead contains the poles.
The identity \((X^n-1)/\Phi_p=(X-1)\sum_{j<n/p}X^{pj}\) gives \(Q_n(\xi)=(n/p)(\xi-1)^2-2\xi\).
The total mean contribution there is bounded absolutely by \((p-1)(4n/p+2)/(n+p)\) before multiplying by the factor of at most two from \(V\).
At the remaining nodes \(|(w-1)f(w)|\le4\), so \(|Q_n(w)|\le6\).
The example therefore attains an absolute upper bound as \(p\) varies, while the smaller-degree lower comparison permits the selected diagonal.

For the coefficient test I obtained \(Q_n=(X^{p+2}-2X^{p+1}+1)\sum_{j<n/p}X^{pj}-2X\).
After multiplication by any integral \(V\) of degree at most \(p-1\), every interior complete block from \(j=2\) through \(n/p-1\) includes all available coefficient layers of the numerator at that residue, since its degree is at most \(2p+1\).
The extra term \(-2XV\) cannot enter these blocks.
Reduction modulo \(X^p-1\) gives the residue of \((X-1)^2V\), nonzero whenever \(V\) is not divisible by \(\Phi_p\).
At least one nonzero integer in each disjoint block proves both lower bounds.
At the remaining monic multiplier of degree \(p-1\), disjoint supports of the two multinacci copies give length \(2(p+2)\).
At degree \(p\), \(X^p-1\) leaves just a trinomial and the shifted reversal, of combined length at most eight.
This proves the minimal degree for that fixed budget and distinguishes it from the smaller signed-cycle threshold.
I found no mathematical gap in the four sections or their cited applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Invariant metric](../../claims/Yin_C_G0147_v63.md#metric) | All invariant real metrics for the signed cycle, partial fraction residues, limiting zero components and the exact infimum. |
| [Finding](#finding) | [Salem minima](../../claims/Yin_C_G0147_v63.md#family) | Progression, complete simple cofactor, root signs, bounded positive interval and full degrees of every power. |
| [Finding](#finding) | [Signed cycle threshold](../../claims/Yin_C_G0147_v63.md#cycles) | Both signs, all smaller padding degrees, discrete pole sums, exact exceptional values and absolute upper bound. |
| [Finding](#finding) | [Coefficient threshold](../../claims/Yin_C_G0147_v63.md#coefficients) | All integer multipliers of the specified degrees, disjoint residue blocks, exceptional monic multiplier and six-term parent. |
| [Finding](#finding) | [Multinacci minimum](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | Single Pisot root, irreducibility, root identity and approach to two. |
| [Finding](#finding) | [Fixed Pisot seed](../../claims/Yin_C_G0147_v26.md#seed) | Uniform torsion order \(32D^2\), simplicity for each fixed seed and the unique Salem minimum. |
| [Finding](#finding) | [Finite-order representation](../../claims/Yin_C_G0147_v59.md#equivalence) | General finite-order presentations compared with the single prescribed signed companion. |
| [Finding](#finding) | [Earlier multiplier test](../../claims/Yin_C_G0147_v57.md#necessity) | Different Euclidean statistic, primitive denominator and scope of its degree obstruction. |
| [Finding](#finding) | [All-order sparse bound](../../claims/Yin_C_G0147_v57.md#all-orders) | Uniform positive logarithmic means on the whole noncyclotomic part of the six-term parent. |
| [Finding](#finding) | [Dyadic limit](../../claims/Yin_C_G0147_v58.md#limit) | Fixed-input relation between primitive soft maxima and the norm rate. |
