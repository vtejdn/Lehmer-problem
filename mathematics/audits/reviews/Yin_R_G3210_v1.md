---
author: Yin
---

# Independent review of Gaussian smoothing and the height sum in C1023 v3

## Finding

I found no mathematical gap in (1)–(6) or in the stated limitations of the comparison at the unit circle.
The exponential decay holds for the two smoothed sums with the parameter ranges in the statement.
The argument leaves the uniform bound for the original one-sided sum open.
This finding concerns the intermediate claim only.

I performed this review at 2027-01-01T07:34 UTC as an isolated agent for Sheng Yin and had no role in developing the proof.
I checked the entire working candidate `Yin_C_G1023_v3.md` with SHA-256 `0E03E764AA5EB822AD1060745C2E10225477C11B62634D418280B4A0A9005AE4`.
I first read the candidate and the relevant mathematical sections of v1 and v2 with assessment histories withheld.
I formed my initial findings before checking the input decisions and the cited source evidence.
I used no proposer dialogue, author defense or earlier proof verdict to establish the argument.

### Local dimensions and the normal tail

In the coordinates of v1 the center has length \(\sqrt b\,r\) and the threshold radius is \(\sqrt b\).
Rotation and division by \(\sqrt b\) take Gaussian noise of coordinate variance \(t/(2\pi)\) to the noise in (1), of variance \(t/(2\pi b)\).
The positive excess of the squared norm becomes \(b(\|Y\|^2-1)_+\).
The density in the new coordinates is \((b/t)^{b/2}\exp(-\pi b\|y-re_1\|^2/t)\), and the total centered second moment is \(t/(2\pi)\).

The integral for \(Q(z)/\phi(z)\) is finite and decreasing for all real \(z\), so \((\log Q)'=-\phi/Q\) decreases.
Exponentiating the tangent bound for \(\log Q\) at 1 gives \(Q(z)\le Q(1)e^{k(1-z)}\) as in (7).
Integration by parts gives \(I_1=1-m\) from the boundary at zero and \(I_{j+1}=jI_{j-1}-I_j\) for \(j\ge1\).
The recurrence gives \(I_2=2m-1\), \(I_3=3-4m\) and \(I_4=10m-6>0\).
The positive integral with factor \(y(y-1)^2\) gives \(I_3-2I_2+I_1=6-9m>0\).
Thus \(3/5<m<2/3\) and \(3/2<k<5/3\).

For \(n=\sqrt{bu}\), membership in the ball forces \(Z_1\le-n(r-1)-\|Z'\|^2/(2n)\) by the tangent bound for the square root.
When \(\|Z'\|>n\), the conditional ball probability is zero and the same upper bound applies.
Independence and symmetry give the first bound of (8).
The remaining Gaussian integral has factor 1 in dimension one and \((1+k/n)^{-1/2}\) in dimension two.

### The two endpoint bounds

The arctangents of \(1/2\) and \(1/3\) lie in \((0,\pi/4)\) and the tangent of their sum is one.
Integrating the quadratic lower bound gives \(505/648>31/40\).
The exponential series from degree four onward for \(e\) has successive ratios at most \(1/5\), giving the upper estimate \(87/32<11/4\).
The degree-four partial sum at \(7/8\) is \(78443/32768>19/8\), and \((17/12)^2-2=1/144\).

For \(b=1\), replacing \(n\ge1\) by 1 gives an upper bound for the majorant on \(r\ge1\).
Its maximum at \(2/k\) is \(4e^{2k-5/2}/(k^3\sqrt{2\pi})\), increasing in \(k\) since \(2-3/k>0\).
At \(5/3\) the coefficient is \(108/125\) and \(e^{5/6}<e<11/4\).
Using \(\sqrt{2\pi}>12/5\) gives the bound \((108/125)(11/4)(5/12)=99/100\), strictly above \(A\) by evaluation at \(r=1\).

For \(b=2\), the maximum of the radial majorant is at 1 if \(kn\ge4\) and at \(4/(kn)\) otherwise.
In the latter range \(\log B(n)\) differs from \(kn-(7/2)\log n-(1/2)\log(n+k)\) by a constant, so convexity reduces the estimate to \(\sqrt2\) and \(4/k\).
At the upper endpoint \(B(4/k)=A/\sqrt{1+k^2/4}\le A\).
At \(\sqrt2\) the logarithmic derivative in \(k\) is \(1+\sqrt2-5/k-1/(2(\sqrt2+k))<0\), since \(5/k>3\).
Putting \(k=3/2\) gives the factor \(2048/243\), exponent \(3\sqrt2/2-3<-7/8\) and squared denominator greater than \((31/5)(35/17)=217/17=625/49+8/833\).
Hence the upper estimate is \((2048/243)(8/19)(7/25)=114688/115425\), strictly between \(99/100\) and \(199/200\).

### The radius power and extension in time

For \(u\ge1\) and \(r\ge1\), the extra power in (9) costs at most \(\exp(b\sqrt u(r-1)/2)\) by \(1+\sqrt u\le2\sqrt u\) and \(\log r\le r-1\).
The remaining exponential rate in units of \(\sqrt u\) is at least \(3\sqrt b/2-b/2\), equal to 1 for \(b=1\) and greater than 1 for \(b=2\).
Also \(r^{2b}\le r^4\) and the maximum of \(r^4e^{-(r-1)}\) is \(256e^{-3}\).
The weights \(1-4\delta\) and \(4\delta\) retain one factor of \(f_b\) and give exactly the exponent \(b(2+\delta+\delta\sqrt u)\).
Using \(\log(199/200)\le-1/200\) and \(\log 2<1\) gives \(-447/409600<-\delta=-50/409600\) for the logarithmic upper bound.
For \(0<r<1\), the case \(n(r-1)\ge-1\) costs at most \(Q(-1)\) by (8).
Otherwise \(\log M_b\le\delta\sqrt b\,n(r-1)<-\delta\sqrt b\).
These estimates give a single \(\rho_0<1\) through \(2\pi\), including arbitrarily small positive times.

For \(s\ge1\), the integrand of \(g_{b,s}\) dominates the ball indicator and is bounded above by \(e^b e^{-b\|Y\|^2}\).
Completing the square gives precision \(n^2+2b\), center \(n^2re_1/(n^2+2b)\) and constant term \(bn^2r^2/(n^2+2b)\).
The integral contributes \((1+t/\pi)^{-b/2}\) times \(\exp(-br^2/(1+t/\pi))\), giving (10) since \(1+t/\pi\le5\).
For \(a\le t\le4\pi\) the power at \(r\le r_-\) gives at most \(r_-^{\delta/\sqrt2}=1/2\).
At \(r\ge R_a\), both logarithms are bounded by \(2+P_a r-r^2/5\le2-r^2/10\le-8\) since \(r\ge10(P_a+1)\).
On the intervening compact interval \(M_b\le R_a^{P_a}\), including the part below 1.

On the compact range with \(a=2\pi\), the continuous density derivative on the ball permits differentiation under the integral.
Integrating its absolute bound over the full space gives \(b/(2t)+(\pi b/t^2)t/(2\pi)=b/t\le1/\pi\).
Here \(|\partial_t\log M_b|\le\delta\log(R_{2\pi}/r_-)/(2\pi)\) because \(b\le2\) and \(\sqrt u\le1\).
The displayed \(C\) therefore bounds the product derivative uniformly and satisfies \(0<C<\infty\).
Since \(\rho-\rho_0=(1-\rho_0)/2>0\), the proposed increment is strictly positive and at most \(2\pi\).
The mean value bound on the compact interval and \(1/2<\rho\) on both tails give (4) up to the same \(T>2\pi\) for both dimensions.

### The weighted approximation and its cutoff

The two integrands agree on the closed ball.
Off the interval, \(y^2-1\ge2(|y|-1)\) gives an integral at most \(1/s\) over both rays.
Off the disk, polar coordinates give \(2\pi\int_1^\infty y e^{-2s(y^2-1)}\,dy=\pi/(2s)\).
Multiplication by the respective density bounds \(t_0^{-1/2}\) and \(2/t_0\) gives \(D(t_0)/s\).
On the compact interval for \(a=t_0\), the stated \(s_0(t_0)\) absorbs \(R_{t_0}^{P_{t_0}}\) at a cost at most \((1-\rho)/2\).
Outside it (10) and the small-radius estimate apply for every \(s\ge1\).
Thus \(\rho'=(1+\rho)/2<1\) works independently of \(t_0\).
At \(r=1\) and fixed finite \(s\), bounded convergence gives \(g_{b,s}(1,t)\to1\) as \(t\downarrow0\), while \(M_b(1,t)=1\).
This confirms the need for the lower cutoff in that uniform assertion.

### The order and the height count

For \(x\ne0\) in the order, a monic integral equation precludes \(|x|_v>1\) at any finite place by strict dominance of its leading term.
Each complex pair contributes twice to the remaining height and to the logarithm of the absolute norm.
Multiplication by \(x\) on a \(\mathbb Z\)-basis of the order has nonzero integer determinant of modulus \(N(x)\).
With common \(t\), multiplication of the local powers gives exactly \(N(x)^{\delta\sqrt u}e^{(2+\delta)\ell_K(x)}\).
There is one saving \(q\) per place, giving the first inequality of (6).

I checked the partition of v2 directly for all \(d\ge1\).
Reversing the primitive polynomial preserves its measure for a nonzero root, so the two height expressions for \(x\) and \(x^{-1}\) give the product formula by subtraction.
Applying it to each difference gives \(\prod_v\delta_v(x,y)^{d_v}=e^{-\ell_K(x)-\ell_K(y)}\) in the notation of v2.
Finite factors are at most one by the ultrametric inequality.
At an infinite place the Vandermonde row divided by \(\max(1,|x_i|_v)^{N-1}\) has norm at most \(\sqrt N\), giving the pair product bound \(N^{N/2}\) by orthogonal projection.
For \(N=\lceil4d\log(2d)\rceil+1\) distinct elements of length at most \(H\), normalized distances at most \(\eta\) at a place of degree \(f\) would therefore require
\[
 e^{-HN(N-1)}\le\eta^{fN(N-1)/2}N^{(d-f)N/2}.
\]
Since \(N\le8d^2+2\le(2d)^4\) and \(N-1\ge4d\log(2d)\), this implies \(\eta^f\ge e^{-2H-1}\), excluding \(e^{-2H-2}\) even when \(d=f\).

Simultaneous inversion preserves the normalized distance, and the two sets stay separate to avoid identifying points.
In each unit ball, cells of side at most \(\eta/\sqrt f\) suffice.
The total cell count is at most \(2(2\sqrt f+1)^f\eta^{-f}\le32e^{2H+2}\).
The occupancy bound \(N-1\le6d\log(2d)\) follows from \(d\log(2d)\ge\log2>1/2\).
On the shell starting at \(j\ge0\), taking \(H=j+1\), dropping \(N(x)^{-\delta\sqrt u}\le1\) and multiplying by \(e^{-(2+\delta)j}\) leaves \(192e^4d\log(2d)e^{-\delta j}\) times \(q^p\).
Summing these nonnegative bounds supplies exactly \(1/(1-e^{-\delta})\).
The fixed bound \(q^p\le(\rho')^{d/2}\) absorbs the degree factor exponentially, uniformly in the stated ranges.

### Boundary loss and source coverage

At \(x=1\), ball membership requires \(Z_1\le0\) at every place, giving a product at most \(2^{-p}\) against original weight one.
The pointwise comparison constant must therefore be at least \(2^p\).
For fixed \(t>0\) the positive ball probability has two continuous radius derivatives near 1 by compact integration.
The normalized reciprocal product is even with value one at zero, hence equals \(1+O_t(z^2)\).
It exceeds \(e^{-c|z|}=1-c|z|+O_c(z^2)\) for sufficiently small nonzero \(z\) and any fixed \(c>0\).
Only the expanding member contributes to the original excess, giving the stated linear coefficient \(-2sb\) in \(|z|\).

I found the source evidence sufficient for the uses below.
I checked the cited local source audits at their identified editions and passages and did not independently inspect the original publications or re-audit their proofs.
BGH21 divides the root expression by the degree of the minimal polynomial, so multiplication by the ambient degree gives exactly \([K:\mathbb Q(x)]\) times the total measure, including \(\log a\).
Den09 supplies the Haar probability convention.
After removing any monomial at zero, Hay59 applies at radius one with nonzero center value.
Adding the interior corrections to the logarithm of the center modulus cancels precisely the negative root logarithms, with integrable boundary zeros contributing zero correction.
LM04 supplies the determinant method, and the partition above establishes the required count without using its numerical counting theorem or its disputed sentence on rationals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1023 v3 statement](../../claims/Yin_C_G1023_v3.md#statement) | I checked (1)–(6), the two local dimensions, the order of the parameter choices and uniformity over orders. |
| [Finding](#finding) | [Normal tail](../../claims/Yin_C_G1023_v3.md#tail) | I checked the tangent inequality on the full real line and both strict bounds for the slope. |
| [Finding](#finding) | [Interval and disk](../../claims/Yin_C_G1023_v3.md#bounds) | I checked the transverse integral, radial extrema, endpoint reduction and rational estimates in (2). |
| [Finding](#finding) | [Radius power](../../claims/Yin_C_G1023_v3.md#scaled) | I checked the interpolation exponent and the two interior cases for all positive times through the endpoint. |
| [Finding](#finding) | [Extension in time](../../claims/Yin_C_G1023_v3.md#extensions) | I checked the completed square, both radius tails and the uniform derivative bound giving a strictly larger time interval. |
| [Finding](#finding) | [Weighted approximation](../../claims/Yin_C_G1023_v3.md#weighted) | I checked the two exterior integrals, density factors and the cutoff dependence of the common threshold. |
| [Finding](#finding) | [Height sum](../../claims/Yin_C_G1023_v3.md#sum) | I checked the norm product, local degrees, partition constants, shell summation and exponential decay. |
| [Finding](#finding) | [Boundary loss](../../claims/Yin_C_G1023_v3.md#limits) | I checked the cost at unity, the reciprocal expansion and the limitation of the comparison. |
| [Finding](#finding) | [C1023 v1 definitions](../../claims/Yin_C_G1023_v1.md#statement) | I used the order, the scaled Euclidean coordinates and the original one-sided weight with both complex embeddings. |
| [Finding](#finding) | [C1023 v1 selection](../../claims/Yin_C_G1023_v1.md#decision-cost-of-absolute-fourier-sums) | I verified the selection of the statement containing these definitions without invoking the Fourier estimates. |
| [Finding](#finding) | [C1023 v2 length](../../claims/Yin_C_G1023_v2.md#statement) | I checked the ambient degree multiplier and the primitive polynomial convention. |
| [Finding](#finding) | [C1023 v2 finite places](../../claims/Yin_C_G1023_v2.md#tails) | I checked the vanishing of the finite contributions for integral elements. |
| [Finding](#finding) | [C1023 v2 partition](../../claims/Yin_C_G1023_v2.md#count) | I rechecked (5) with normalized distances, inversion and the local degree at the chosen place, including degree one. |
| [Finding](#finding) | [C1023 v2 selection](../../claims/Yin_C_G1023_v2.md#decision-height-sum-and-one-group-of-powers) | I verified that the cited decision selects the counting argument, which uses no separation estimate from the later section. |
| [Finding](#finding) | [BGH21 v5, §2, p. 4](../literature/BGH21/Yin_U001.md#normalization) | I checked the local degree weights for any containing field and the denominator in the minimal polynomial formula. |
| [Finding](#finding) | [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization of the integral. |
| [Finding](#finding) | [Den09 audit deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum with multiplicities and leading coefficient from the centered formula. |
| [Finding](#finding) | [Hay59, Part I, §1.2, pp. 3–4](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses and signs of (1.2) and the treatment of zeros on the circle. |
| [Finding](#finding) | [LM04, published pp. 284–285](../literature/LM04/Yin_U001.md#vandermonde) | I checked the determinant method of Lemma 1 and its use with separately scaled rows in v2. |
| [Finding](#finding) | [LM04, published p. 277](../literature/LM04/Yin_U001.md#rational) | I checked that the local normalization avoids the disputed assertion about positive rationals. |
