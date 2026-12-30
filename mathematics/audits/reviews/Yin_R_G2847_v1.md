---
author: Yin
---

# Sampling one primitive orbit in the lifted trace pencil

## Finding

At 2026-12-30T09:44 UTC I found the full argument of C992 v7 valid for (1)–(3) with the stated hypotheses and uniformity.
I reviewed the entire 22,268-byte working file with SHA-256 `156ED121A196C1C4EE75E577F0C18820FBEB24B966A6D98D1D522FDEE4563A6B`.
I was the isolated Codex reviewer for Sheng Yin and had no role in developing the proof.
I formed my initial findings from the candidate and the mathematical portions of its cited inputs, including the source formulas, before consulting project decisions or earlier reviews.
I then checked the relevant decisions, earlier evidence and source passages at the scopes below.
I checked the new arguments independently throughout.

### The reduced pencil and the signs in (4)

Reciprocity gives \(P(X)=\prod_\alpha(1-\alpha X)\), so the coefficient of \(X^j\) in \(\partial P/P\) is \(-t_j\) for \(j>0\).
The identity \(-Y=gH+\sum_{j=1}^T r_jX^j\) uses \(r_T=2g\) and gives the integral series for \(L/A\) by subtraction and division by \(D\).
Multiplication by \(A\) proves integrality even for overlapping coefficient ranges.
Both endpoint coefficients of \(L\) in grade \(d+T\) vanish.
Irreducibility and positive measure exclude roots of unity from \(P\), and separability gives \(DL(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0\).
At a zero of \(H\) the value is \(DL(\xi)=-P(\xi)Y(\xi)\).
Thus common division removes precisely the inactive simple factors, preserves integral coefficients over the respective rings and subtracts zero from each measure and from \(h\).
The sum of \(-Y(\xi)\) over the grid is \(Td\), and rationality makes the nonempty active set a union of whole primitive orbits.
The reduced entries have degree \(n=d+N\), constant one and unit leading coefficients.
The relation \(C_++C_-=2A_0\) now gives coprimality of \(C_+\) and \(A_0\).

In C147 v304 (2) the original rows \(L,A\) with identity matrix have height \(h\), denominator measure \(\mu\le1\) and full simple nontorsion pole polynomial \(P\).
This gives \(\log(1/\mu)\le24h+O(1)\).
For \(R=C_+/A_0\), the logarithmic derivatives of \(R/(2-R)\) and \(2-R\) are respectively \(2f/(2-R)\) and \(-Rf/(2-R)\).
Each numerator root of \(R\) contributes \(z/(z-\alpha)\) to \(f\), and each denominator root contributes its negative.
For an exterior root the unsigned term is \(1-1/(1-z/\alpha)\), and for an interior or boundary root it is the conjugate of \(1/(1-\bar\alpha z)\) almost everywhere.
Grouping by sign and range as in v2 bounds the modulus by four kernel sums in absolute value and the absolute exterior constant.
After division by \(n\) each group \(Z_j\) has nonnegative real part in the disk and center value at most two.
The bound \(1+|Z_j|\le2|1+Z_j|\) and Jensen applied to \(1+Z_j\) give an absolute bound for each positive logarithmic integral.
The larger absolute auxiliary derivative divided by \(|f|\) dominates \(\max(1,|R|)/|2-R|\).
Since \(m(C_-)=b\), the negative part of \(\log|f/n|\) costs \(\log n-m(f)+O(1)\) in the height inequality.

The poles of \(R\) make \(F\ne0\), and \(\partial R=Rf\) gives \(V=b-\mu+m(f)-\log M\).
Substitution gives \(h\le 2b-\mu+\log(n/M)-V+O(1)\).
Also \(\int u_+\le h+\log 2-\mu+\log(n/M)+O(1)\) by the triangle inequality for \(B_+\) and the positive logarithm bound for \(f/n\).
Using \(1\le n/M\le K\) and \(U=2\int u_+-V\) gives (4), including the coefficient \(-3V\).
For \(M<4\) the leading coefficient of \(F\) is a nonzero Gaussian integer, so \(m(F)\ge0\) gives \(V\ge-2\mu-\log M\), covering orders one and two as well.

### Smoothing and local concentration

For a nonzero root the boundary logarithm after removing its mean is \(\log|1-e^{-v+iy}|\), where \(v\) is the absolute logarithmic radius.
Smoothing replaces \(v\) by \(v+s\), and the derivative of the corrected change is \(\mathcal P_{v+s}(y)/2\).
Thus each nonzero off-circle root contributes its full Poisson distribution at depth \(v\), a root on the circle contributes a point mass and a root at the origin contributes uniform mass.
The last case gives exactly \(s/2\).
Integration of the nonnegative kernels gives (5) with mean \(s\deg Z/2\), including the integrable singularities at boundary roots.
For \(|y|\le s\le1\) and \(s/2\le r\le s\) the kernel is bounded below by an absolute multiple of \(1/s\).
This controls mass in the arc for arbitrary radial depths.

In v5 take the integer scale \(m_0=\lceil J\rceil\le2J\).
The inequalities \(d,dE,N\le m_0\) and \(s\ge1/J\ge1/m_0\) suffice in the two variance calculations.
In the reflected energy estimate the diagonal and discriminant together cost at most \(d\log(2R_0/d)+dE\) at \(R_0\ge m_0\).
The remaining terms are \(O(m_0)\), so the low frequencies cost \(O(m_0s)\) in squared norm and the higher blocks cost \(O(\sum_{j\ge0}2^{-j}(1+j))\).
For \(Q\), C345 v934 (3) at \(\eta=1/8\) counts all primitive numerators even in arcs containing several of the same order.
Integration against \(\min(1/a,s^2/a^3)\) gives \(O((Ns)^{1/2}+(Ns)^{9/16})\).
Since \(Js\ge1\), these bounds give (7) with an absolute constant independently of grid density.
Subtracting the two copies of \(\log|A_0|\) in \(u\) gives exactly (8).

For a nonempty collection of heavy cells, take \(c\) small enough to absorb the mean with \(2c\le1\), then take \(C\ge4\pi/c\).
For \(CK\le\lambda\le2n\) this gives \(4\pi/M\le s=c\lambda/J\le1\) and \(s\ge1/J\).
Every point in a selected cell lies within distance \(s/2+\pi/M\le3s/4\) of each evaluation point in its test arc.
The cell measures are disjoint restrictions, so contributions add on overlaps even for diffuse mass.
The integrated lower bound is \(\gg B\lambda s\), and the mean costs at most \(cB\lambda s/(2\pi)\).
The error from \(P_su-u\) is at most \(2U\).
Absorbing the square root term from (7) costs \(O((Js)^{9/8}/\lambda)=O(\lambda^{1/8})\).
Division gives the tails \(KU/\lambda^2\) and \(K/\lambda^{15/8}\), both bounded at \(CK+\sqrt{K(1+U)}\) and integrable there against \(\lambda^{7/4-1}\).
This proves (6) also when the proposed tail is empty.

At radius \(1/(2M)\) the cell kernel is bounded by \(O(M/(1+j)^2)\) at circular index distance \(j\), including adjacent cells.
Summing translates with probability \(1/M\) and applying contraction gives (10).
After \(P_{s/2}\) the integrals in (5) run from \(s/2\) to \(3s/2\).
Thus the cost in (11) is \(O(tW)\), where \(W=K+\sqrt{K(1+U)}\), since \(s=t/M\), \(1\le t\le M\) and \(sn\le tK\).

### The moment and covariance estimates

I read the rendered MV86 definition (1) and theorem (5) on printed pages 311–312 of the 1986 Annals article.
The local scan has SHA-256 `2ADD66BF98F6965FDA16FB98D27391044942F7303798DD18F988EB4A4D54ECFF`.
The unnormalized sum runs over \(q\) starting positions and the density is \(M/q\).
I accept the theorem at statement scope for fixed even powers \(2,24\), with both terms after division by \(q\).
I did not audit the source proof.

In turns the scaled left endpoint is uniform modulo \(q\).
Conditional on its fractional part the starting integer is uniform modulo \(q\), and the length \(l\) is one of the two neighboring integers to \(2qa\) almost surely.
This includes wraparound and the full interval at \(a=1/2\).
For \(l=0\) the conditional centered count vanishes.
The conditional mean \(z=lM/q\) has expectation \(2Ma\) and satisfies \(0\le z\le2Ma+1\).
Hence \(\mathbb E z^{p/2}\le2Ma(2Ma+1)^{p/2-1}\), and \(|z-2Ma|\le1\) gives \(\mathbb E|z-2Ma|^p\le4Ma\).
This verifies (13) also below unit mean.
Centering removes the constant endpoint of the decreasing kernel.
Substitution \(a=sy\) in the derivative integral gives the powers \((Ms)^{-1/2}\) and \((Ms)^{-23/24}\), with convergent integrals at both ends.
The first controls both up to an absolute factor for \(Ms\ge1/2\).

The dyadic differences pair \(D_{s/2}\) with \(P_{s/2}(u-P_su)\) because the latter has zero mean.
At the first \(s\ge1/2\) the remaining difference from \(V\) pairs \(D_{s/2}\) with \(P_{s/2}u-V\).
This subtraction removes the leading scalars and \(\log M\).
Each nonzero root then costs a bounded logarithm since the radius is at most \(e^{-1/4}\), and zero roots contribute nothing.
The resulting bound is \(O(n)=O(tK)\) since \(t\ge M/2\).
Both second factors have \(L^1\) norm at most \(2U\) and \(L^{3/2}\) norm \(O(tW)\) by the \(7/4\) estimate or the terminal bound.

For large \(t\) the region \(|D_{s/2}|\le t^{-1/4}\) costs at most \(2Ut^{-1/4}\).
On its complement the cubic integral is \(O(t^{21/4-12})=O(t^{-27/4})\).
Hölder gives \(O(t^{-5/4}W)\) there.
Both sums are dyadic, and the finitely many earlier scales cost \(O_{T_0}(W)\).
Choosing \(T_0\) in terms of \(\epsilon\) alone and using \(\sqrt K\le K\) and Young's inequality for \(\sqrt{KU}\) proves (14) uniformly even for unbounded \(K\).

### The logarithm of the derivative and the neighboring factors

The full divisor product has derivative of modulus \(q\) on the orbit.
Removing a missing divisor \(q/p^a\) subtracts \(\varphi(q/p^a)\log p/M\) from its mean logarithm.
Adding an active order \(qp^a\) contributes \(+\log p\), because the resultant exponent is then \(M\).
Every other added or removed order contributes zero by Lou97.
The absolute formula includes the smaller index one by \(\Phi_m(1)\), and a reversal sign disappears in the modulus.
The positive terms sum to at most \(N/M\) by \(\log p\le p-1\le\varphi(qp^a)/M\) and distinctness.
In \(\log(q/M)=\sum_{p\mid q}1/p+O(1)\), primes with \(q/p\) active cost at most \(N/M\) by their distinct smaller orbits.
For all other primes dividing \(q\) the missing divisor removes at least \((\log p)/p\), covering \(1/p\) for \(p\ge3\) with only a bounded loss at two.
This proves the upper bound (15).

The sampled root itself contributes \(\log(1-e^{-1/M})\le-\log M\).
The remaining unsmoothed product has modulus \(|Q'(\xi)|\), and dropping the negative degree correction bounds its increase by (5).
For \(Nv\le1\), C345 v934 (14) bounds the ordered distinct pairs by \(O(N\sqrt{Nv})\).
For \(Nv>1\), every counted pair contributes overlap at least \(v\) in turns.
Using (13) and the all-order variance gives \(B(v)/M\ll (N/M)(Mv+\sqrt{Mv})\), yielding the other two ranges of (18).
The endpoint term costs \(O(N/M^2)\).
Integration against \(1/v\) up to \(1/N\) and then up to \(1/M\) costs \(O(N/M)\) on each interval, including \(N=M\).
Above \(1/M\) the bound integrates to at most a constant times \((N/M^2)\int_{1/M}^{1/2}v^{-2}\,dv\).
This gives (17) with the full term \(-\log M\) from the sampled root and requires no separation assumption.

### The orbit norm and the limiting assertions

In (19) inversion permutes the primitive points.
For each root the smoothed nonconstant term gives the divisor sum by Möbius inversion of the products \(1-z^l\).
Since \(1-e^{-1/M}\le |1-z^l|\le2\), the absolute error divided by \(M\) is \(O(\tau(q)\log(2M)/M)\) per root, including roots on the circle.
The summed constant term is \(\mu\).

At an active point the first term of \(F\) vanishes and the second gives \(-\xi C_+(\xi)P(\xi)Q'(\xi)\).
Both products of values of \(C_+\) and \(P\) are nonzero determinants over \(\mathbb Z[i]\) on the free quotient by the monic \(\Phi_q\).
Evaluation over \(\mathbb C\) diagonalizes these maps, and each determinant has modulus at least one regardless of splitting over \(\mathbb Q(i)\).
Thus the mean logarithm of \(|F|\) is at least \(L_q\).
Positivity in (5) bounds this mean above by the smoothed one plus \(n/M\).
Writing \(S=\int P_{1/M}u\,d\omega_q\), the two copies of \(Q\) give
\[
 L_q\le\log M+2(L_q-\log M)+S+O(K+W_q),
 \qquad -S\le L_q-\log M+O(K+W_q).
\]
Here \(2\mu\) and \(n/M\) are absorbed by \(O(K)\).
Consequently (15) and (14) give \(-V\le U/10+O(K+W_q)\).
In (4) this leaves \(7U/10\) on the left, and \(b\ge0\), \(1+\log K\ll K\) complete (1).

For fixed \(0<\gamma<1\), the assumption \(d\le N^{1-\gamma}\) gives \(d(1+E)=o(N)\) since \(E\le\log d\).
In \(\varphi(q)^2/q\) only the exact prime power \(2\) can give a factor below one, giving \(q\le2M^2\le2N^2\) also for \(q=1\).
The elementary prime-power bound on \(\tau\) at exponent \(\gamma/4\) gives \(d\tau(q)\log(2M)\ll_\gamma N^{1-\gamma/2}\log(2N)=o(N)\) uniformly.
Thus \(J\le2N\) and \(W_q\le N/M\) beyond a threshold depending only on \(\gamma\).

For the other hypothesis the product of \(D(L/G)(\alpha)=Q(\alpha)\alpha P'(\alpha)\) uses a nonzero integral norm and \(\prod_\alpha|\alpha|=1\).
Squaring gives \(D^{2d}\le\Delta(P)\Delta(PQ)/\Delta(Q)\) for absolute discriminants.
The denominator is at least one, and the two Vandermonde estimates give v5 (11).
If \(n\le d^{1+\beta/2}\), its right side is \(o(d^{1+\beta})\) for fixed \(\beta>0\), contradicting \(\log D\ge d^\beta\) eventually.
Hence \(N\ge d^{1+\beta/3}\) eventually and one may take \(\gamma=\beta/(3+\beta)\).
This proves (2) with absolute implied constant, including \(D=5^d\) at \(\beta=1\).

Bounded degree and \(\mu\le1\) would bound every integer coefficient by the elementary symmetric sums in roots of modulus at most \(e\).
Thus \(\mu\to0^+\) forces \(d\to\infty\).
Under either growth assumption the same constant in \(x\le C(b+N/M)\) works simultaneously for every active order on a tail.
Once \(Cb\le x/2\), each \(M/N\le2C/x\), and the fractions sum to one.
This proves both assertions of (3) with only the stated threshold dependence.
The argument allows many small orbits and leaves the existence of representatives with \(b=o(x)\) open.

### Scope of the input checks

I verified the selected decisions for the cited claim inputs and checked the elementary divisor bound directly.
For C992 v1, v2, v3 and v5, C147 v304 and C345 v934, removing the assessment append and its separating blank line reproduces the respective reviewed SHA-256 digests in R2829, R2830, R2832, R2834, R2547 and R1836.
I used these checks for the unchanged inputs only.
The order estimates use the finite KMY25 bounds with positive vertex support on both sides and valuations on the retained vertices, as specified in C345 v934 and R1836.
The factorial moment removes exactly the diagonal \(2Na\), which is essential at small radii.
I used Den09 and Lou97 at the recorded statement and applicability scope, including the corrected count in the Lou97 inspection.
I did not re-audit the original source proofs or the full ancestry of the established project inputs.
This intermediate review makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0992_v7.md#origin) | I checked the distinction between full-grid density and the fraction on one primitive orbit. |
| [Finding](#finding) | [C992 v7](../../claims/Yin_C_G0992_v7.md#statement) | I checked all data, the total measure, (1)–(3), both growth hypotheses and the quantifiers on constants. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0992_v7.md#pencil) | I checked the three derivatives, the height and both estimates in (4), including bounded orbit sizes. |
| [Finding](#finding) | [Root measures](../../claims/Yin_C_G0992_v7.md#poisson) | I checked (5) for every root type, the mass normalization and the local lower bound. |
| [Finding](#finding) | [Cell estimates](../../claims/Yin_C_G0992_v7.md#mass) | I checked (6)–(11), the choice of constants, overlaps, tail integration and smoothing scales. |
| [Finding](#finding) | [Central moments](../../claims/Yin_C_G0992_v7.md#moments) | I checked the conditional integer counts, the small means and the derivative integral in (12)–(13). |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_G0992_v7.md#covariance) | I checked the dyadic identities, the centered last term and uniform absorption in (14). |
| [Finding](#finding) | [Cyclotomic derivative](../../claims/Yin_C_G0992_v7.md#derivative) | I checked both resultant directions in (16) and the upper bound (15) including the prime two. |
| [Finding](#finding) | [Neighbors](../../claims/Yin_C_G0992_v7.md#near) | I checked the self factor, all three pair ranges and the integrated bound in (17)–(18). |
| [Finding](#finding) | [Sample norms](../../claims/Yin_C_G0992_v7.md#sample) | I checked (19), both nonzero determinants, the sign of the surviving derivative term and the proof of (1). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0992_v7.md#large-modulus) | I checked the determinant estimate, both thresholds, the maximum and the number of active orders in (2)–(3). |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#statement) | I used (1)–(3) with all allowed periods and representatives. |
| [Finding](#finding) | [Trace expansion](../../claims/Yin_C_G0992_v1.md#period) | I checked the coefficient at the end of the period, integrality and the two endpoint cancellations. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G0992_v1.md#division) | I checked the simple surviving roots, integral quotient and equality of the conjugate measures. |
| [Finding](#finding) | [Fourier sum](../../claims/Yin_C_G0992_v1.md#crossings) | I checked the sum of weights in (11) giving nonemptiness. |
| [Finding](#finding) | [C992 v2](../../claims/Yin_C_G0992_v2.md#loss) | I checked the uniform derivative bound (5) and the height comparison before (6) at the reduced degree. |
| [Finding](#finding) | [C992 v3](../../claims/Yin_C_G0992_v3.md#poisson) | I used the one-root identity (6), including unit and zero roots. |
| [Finding](#finding) | [C992 v5](../../claims/Yin_C_G0992_v5.md#statement) | I checked the density hypothesis of the earlier grid test as context. |
| [Finding](#finding) | [Reduced entries](../../claims/Yin_C_G0992_v5.md#reduction) | I checked the normalization, nonemptiness, degrees, height and three quotients after division. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0992_v5.md#discriminant) | I checked (6)–(7) with scale equal to the ceiling of J and no sampling assumption. |
| [Finding](#finding) | [Primitive variance](../../claims/Yin_C_G0992_v5.md#cyclotomic) | I checked the count of all numerators and the two centered powers in (8) at that scale. |
| [Finding](#finding) | [Modulus](../../claims/Yin_C_G0992_v5.md#periods) | I checked (11) from the reduced resultant and the two absolute discriminant bounds. |
| [Finding](#finding) | [C345 v934](../../claims/Yin_C_G0345_v934.md#orders) | I checked the finite order set convention including order one. |
| [Finding](#finding) | [Variance](../../claims/Yin_C_G0345_v934.md#variance) | I used (3) for complete primitive orbits at every radius in turns. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0345_v934.md#kmy) | I checked the ranges of the weighted estimates supporting (3). |
| [Finding](#finding) | [Positive support](../../claims/Yin_C_G0345_v934.md#positive-support) | I checked the restriction on both vertex sets and the strict improvement on deletion. |
| [Finding](#finding) | [All numerators](../../claims/Yin_C_G0345_v934.md#large-radii) | I checked that periodized overlaps count each numerator, with the exact diagonal. |
| [Finding](#finding) | [Arbitrary orders](../../claims/Yin_C_G0345_v934.md#all-orders) | I checked that the summation gives (3) without an order comparability condition. |
| [Finding](#finding) | [Close pairs](../../claims/Yin_C_G0345_v934.md#gaps) | I applied (14) with exponent one half to ordered distinct pairs when the scaled radius is at most one. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | I checked (2) for the full simple nontorsion pole class and the original integral rows. |
| [Finding](#finding) | [C147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | I verified the elementary divisor bound for any fixed positive exponent. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used the v1 total root formula, normalized Haar integral and convention at boundary zeros. |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | I used the inspection of pages 75–77 for both resultant directions and the linear factors. |
| [Finding](#finding) | [MV86](../literature/MV86/readme.md#moments) | I compared the moment normalization and both terms against the printed theorem. |
| [Finding](#finding) | [MV86 p. 311](../../literature/pdf/MV86.pdf#page=2) | I read the density and the full-period sum in (1). |
| [Finding](#finding) | [MV86 p. 312](../../literature/pdf/MV86.pdf#page=3) | I read (5) for fixed moment order and checked its use at powers two and twenty-four. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I matched the reviewed v1 text and checked coverage of the trace expansion and division. |
| [Finding](#finding) | [R2830](Yin_R_G2830_v1.md#finding) | I matched the reviewed v2 text and checked coverage of the derivative and height estimates. |
| [Finding](#finding) | [R2832](Yin_R_G2832_v1.md#finding) | I matched the reviewed v3 text and checked coverage of the rootwise correction. |
| [Finding](#finding) | [R2834](Yin_R_G2834_v1.md#finding) | I matched the reviewed v5 text and checked coverage of the two variances and reduced discriminant inequality. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked the reviewed v304 text and the coverage of arbitrary presentations and whole pole classes in (2). |
| [Finding](#finding) | [R1836](Yin_R_G1836_v1.md#finding) | I checked the reviewed v934 text, source qualifications and coverage of the variance and close pairs. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption and its objective as context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and unrestricted alternatives solely to delimit this finding. |
