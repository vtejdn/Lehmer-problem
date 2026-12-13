---
author: Yin
---

# Independent review of the two covering estimates in C0917 v143

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of both rows of [v143 (1)](../../claims/Yin_C_G0917_v143.md#statement) under their separate hypotheses.**
I found no mathematical gap, unresolved premise or necessary source correction.
Fix \(0<\eta<1\), \(A\ge1\) and \(\epsilon>0\), and take \(I\subseteq[\eta M,M]\cap\mathbb Z\) with \(k=|I|\to\infty\) and \(\log(2M/k)=o(k)\).
For each row satisfying its hypotheses, eventually at most \(\exp(\epsilon k)\) centers in \(\mathbb R^I\) cover the images of all eligible real lists at radius \(\epsilon\) in \(d_I\).
One sufficiently small \(c=c(\eta,A,\epsilon)>0\) works for both rows.
The statement does not count a union over choices of \(I\) or \(M\).

I reached this finding at 2026-12-13T11:25 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and review instructions without proposer discussion, defense or a prior verdict on it.
I checked the entire working candidate, lines 1–138, 7,578 bytes, SHA-256 `5CFE18434BAA85C903A3B42BD0717E79B72918F7A6D7D6CC3BA435B5A175BFBF`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the reviewed text independently of that base.
I worked through both estimates and checked the required premises in the mathematical texts before consulting the earlier R findings listed below.

### Costs and the finite set of vectors, lines 10–71

With probability arclength \(dt\), the density \(\sum_{l=1}^M(l/M)^a x_l\mathrm e(lt)\) realizes the prescribed positive frequencies.
For either cost bound \(b>0\), take a measure of variation at most \(B=2b\) and divide it by \(B\).
Its first \(M\) coefficients are real, so taking their real parts recovers exactly the scaled data, even when some entries vanish.
This uses one common scale for all centers without assuming attainment of the infimum.

For \(h_j=\chi(j/M)\) the absolute sum is \(O(M)\).
Integrating the differences of \(\chi'\) on translated cells gives \(\sum_j|\Delta^2 h_j|\le {\rm Var}(\chi')/M\), the [v113 cutoff estimate](../../claims/Yin_C_G0917_v113.md#weights) with scale \(M\ge1\).
Multiplying the kernel by \((1-\mathrm e(t))^2\) and using \(|1-\mathrm e(t)|\ge4\|t\|\) gives the other bound \(O(1/(M\|t\|^2))\) away from zero.
Together these give the asserted bound everywhere for one fixed smooth cutoff.

Grid averaging keeps \(j\equiv l\bmod 5M\).
Since \(|j-l|\le3M\), only \(j=l\) survives, with coefficient one and phase \(\mathrm e(-lt)\), including \(l=M\).
In each distance interval \([q/(5M),(q+1)/(5M))\) there are at most four grid points, so the normalized absolute sum is bounded by a constant times \(\sum_{q\ge0}(1+q^2/25)^{-1}\).
For a measure \(\sigma\) of variation at most one put \(w_b=(5M)^{-1}\int D(t_b-t)\,d\sigma(t)\).
Thus \(\sum_b(|\Re w_b|+|\Im w_b|)\le\sqrt2\sum_b|w_b|\le H\) for an absolute \(H>0\).
The real part of \(w_b\mathrm e(-lt_b)\) is \((\Re w_b)\cos(2\pi lt_b)+(\Im w_b)\sin(2\pi lt_b)\).
Using the signs, scaling the atoms by \(H\) and assigning unused probability to zero gives \(D_0\le20M+1\le21M\) atoms with coordinates bounded by \(H\).
Only containment in this convex hull is needed.

### Sampling and the first row, lines 73–96

For independent draws \(Z_j\) from the convex weights, let \(u=\mathbb E Z_1\) and \(\bar Z=s^{-1}\sum_{j=1}^s Z_j\).
The centered cross terms vanish in the real Hilbert inner product, giving
\[
 \mathbb E\|B\bar Z-Bu\|^2
 =\frac{B^2}{s}\big(\mathbb E\|Z_1\|^2-\|u\|^2\big)
 \le B^2R^2/s .
\]
For each target some realization has error at most \(BR/\sqrt s\).
The centers depend only on the \(D_0\) nonnegative integer multiplicities summing to \(s\).
Their number is at most \(\binom{D_0+s-1}{s}\le[\exp(1)(1+D_0/s)]^s\) by \(s!\ge(s/\exp(1))^s\).
In (2) the factor \(e\) is the base of natural logarithms.

Apply \(K\) to each full atom before restricting to \(I\).
Its \(n\)-th output has absolute value at most \(H\sum_{d\mid n}1/d\), so the norm \(\|\cdot\|_2/\sqrt k\) is at most \(H\sqrt A\).
Put \(Q=\log(2M/k)\ge\log 2\) and \(0<\delta\le1\).
Since \(Q=o(k)\), eventually \(s=\lfloor\delta k/Q\rfloor\ge\delta k/(2Q)\).
With \(B=2c\sqrt{k/Q}\) the error in \(d_I\) is at most \(r=2\sqrt2 Hc\sqrt{A/\delta}\).
For the number \(N_0\) of centers, (2) gives
\[
 \log N_0
 \le \frac{\delta k}{Q}\left[1+\log\!\left(1+21\exp(Q)Q/\delta\right)\right]
 \le \delta k\left[2+\frac{1+\log(22/\delta)}{\log 2}\right].
\]
Here \(2M/k=\exp(Q)\) and \(Q\le\exp(Q)\).
This is uniform even for unbounded \(M/k\), with no extra \(\log k\) from ordered samples.

### Second row and the divisor matrix, lines 98–120

For \(v_l=(l/M)x_l\) use the ordinary Euclidean norm in \(\mathbb R^M\), \(R=H\sqrt M\), \(B=2c\sqrt k\) and \(s=\lfloor\delta k\rfloor\ge\delta k/2\) eventually.
Let \(N_1\) count the scaled empirical means.
Under \(M\le Ak\), for each \(v\) we can select such a mean \(p\) with
\[
 \log N_1\le\delta k[1+\log(1+42A/\delta)],
 \qquad
 \|v-p\|_2\le2\sqrt2 Hc\sqrt{M/\delta}\le r\sqrt k .
\]
Choose \(\delta\) so the displayed bounds for \(\log N_0\) and \(\log N_1\) are at most \(\epsilon k\) and \(\epsilon k/2\), respectively.
Both coefficients of \(k\) tend to zero with \(\delta\).

For \(l=n/d\), the factor \(M/l\) undoing the weight combines with \(1/d\) to give \(M/n\).
Thus \(Tv=(Kx)|_I\) with exactly the stated Möbius sign and zero off divisibility.
The column at one can indeed be long.
For instance on \(I=[M/10,M]\cap\mathbb Z\) at most \(M\sum_{q\ge2}q^{-2}\le3M/4\) indices are nonsquarefree, leaving at least \(3M/20\) entries of modulus at least one in that column.

For the positive singular values write \(T=\sum_i s_i u_i w_i^{\mathsf T}\) with orthonormal systems on each side.
Then \(P=\sum_i u_i w_i^{\mathsf T}\) satisfies \(P^{\mathsf T}P=\sum_i w_iw_i^{\mathsf T}\), a projection.
Consequently
\[
 \sum_i s_i=\operatorname{tr}(P^{\mathsf T}T)
 \le\sum_l\|T_{\cdot l}\|_2
 \le\eta^{-1}\sum_{l=1}^M\sqrt{\lfloor M/l\rfloor}
 \le 2M/\eta .
\]
The first inequality pairs columns with \(\|P_{\cdot l}\|_2\le1\).
The second counts multiples and uses \(M/n\le1/\eta\), and the last uses \(\sum_{l\le M}l^{-1/2}\le1+\int_1^M t^{-1/2}\,dt\).

### Covering the transformed error, lines 122–138

In the metric of the conclusion the residual is represented by \(T(v-p)/\sqrt k\).
It belongs to the image of the Euclidean unit ball under \(rT\), with coordinates \(a_i z_i\) along \(u_i\), \(a_i=rs_i\) and \(\sum_i z_i^2\le1\).
All axes at most \(\epsilon/2\) together contribute squared error at most \(\epsilon^2/4\), including equality at the threshold.
In the remaining span the projected ellipsoid \(E\) contains \((\epsilon/2)B_2\), where \(B_2\) is its Euclidean unit ball.
A maximal \(\epsilon/2\)-separated subset covers \(E\) at that radius.
The balls of radius \(\epsilon/4\) have disjoint interiors and lie in \(E+\tfrac12 E=\tfrac32 E\).
The volume ratio in this span gives the count \(N_2\) with
\[
 \log N_2\le\sum_{a_i>\epsilon/2}\log(6a_i/\epsilon)
 \le\frac{6r}{\epsilon}\sum_i s_i
 \le\frac{12Ar}{\eta\epsilon}k .
\]
If the span is zero, use the single center zero.
It suffices now to choose \(c>0\) so that
\[
 r\le\min\{\epsilon/2,\ \eta\epsilon/(8A),\ \eta\epsilon^2/(24A)\}.
\]
This also bounds the retained dimension by \(2r\sum_i s_i/\epsilon\le k/2\).
For each \(p\) use centers \(Tp+\sqrt k\,y\) with \(y\) in the same projected net, extended by zero.
The two orthogonal errors give \(d_I\le\epsilon/\sqrt2\), and \(\log(N_1N_2)\le\epsilon k\).
The first row already has error at most \(r\).
The second uses no divisor average, but the column sum alone gives a bound proportional to \(M\) before using \(M\le Ak\).
This proof supplies no uniform second row for arbitrary sparse \(I\).

### Dependency and source scope

The [v26 definition](../../claims/Yin_C_G0917_v26.md#reflection) uses real even signed measures.
These are admissible for \(B_0\), and v143 explicitly permits complex measures without requiring a converse comparison.
The [v113 definition (3)](../../claims/Yin_C_G0917_v113.md#weights) gives \(B_1\) at \(a=1,m=M\) alone, bounded above by the maximum in [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure).
Of these project references only the pointwise second-difference argument in v113 supplies a proof estimate.
I compared these interfaces with [R1545](Yin_R_G1545_v1.md#finding), [R1702](Yin_R_G1702_v1.md#finding) and [R1689](Yin_R_G1689_v1.md#finding).
For the [v120 motivation](../../claims/Yin_C_G0917_v120.md#statement), \(x_l=s_l/l\) gives \((Kx)_n=y_n\) directly, consistent with [R1709](Yin_R_G1709_v1.md#finding).
The current v113 and v120 bodies differ in digest from the candidates in those reviews.
I checked the indicated passages directly and rely on no transfer of either whole-proof verdict.
No density, rounding, valuation or arithmetic obstruction theorem enters (1).

I checked [Tropp, Tro21, corrected March 2023, §9.7, Proposition 9.15 and proof, pp. 76–77](https://tropp.caltech.edu/notes/Tro21-Probability-High-LN-corr.pdf#page=86).
The finite Euclidean unit-ball argument applies after scaling on the atoms' finite span.
Tropp uses \(4/s\) for the mean square and counts ordered samples.
Exercise 9.16 asks for an improved count.
The sharper variance and multiset count are justified locally, so the citation correctly attributes the method.
The packing step also agrees with [Tro21, Propositions 9.11 and 9.13, pp. 73–75](https://tropp.caltech.edu/notes/Tro21-Probability-High-LN-corr.pdf#page=83).
I checked the real rectangular singular value decomposition and matrix pairing at statement and convention level in [Tropp, Tro22, Notation, PDF p. 13](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=13).
I accept this standard finite-dimensional input without a separate proof audit of the decomposition.
I found the sources adequate for the uses above.

This independent mathematical review makes no adoption decision.
It covers neither subsequent applications to integral lifts nor completion of the [unrestricted Lehmer Task](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v143 statement](../../claims/Yin_C_G0917_v143.md#statement) | Both rows of (1), separate hypotheses, common parameter dependence, eventual bounds, ambient centers and scope. |
| [Finding](#finding) | [v143 costs](../../claims/Yin_C_G0917_v143.md#costs) | Full real input, Möbius transform, both complex interpolation costs, free coefficients, normalized metric and quantifiers. |
| [Finding](#finding) | [v143 grid](../../claims/Yin_C_G0917_v143.md#grid) | Kernel and sampling identities, finite real convex hull, common scaling, variance, count (2) and source attribution. |
| [Finding](#finding) | [v143 unweighted moments](../../claims/Yin_C_G0917_v143.md#value) | Full transform before restriction, divisor average, floor, uniform logarithmic count and first radius. |
| [Finding](#finding) | [v143 derivative moments](../../claims/Yin_C_G0917_v143.md#derivative) | Full Euclidean sampling, weighted matrix, singular values, all axes, packing, restoration of scale, counts, constants and sparse limitation. |
| [Finding](#finding) | [v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | Final first-weight infimum in (3) and pointwise kernel proof at scale M for a fixed smooth cutoff only. |
| [Finding](#finding) | [v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex infima and maximum in (1) for the comparison only. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Positive Fourier convention and original real even interpolation definition only. |
| [Finding](#finding) | [v120 statement](../../claims/Yin_C_G0917_v120.md#statement) | Identification of the reflected Euler data with the indicated divisor transform for motivation only. |
