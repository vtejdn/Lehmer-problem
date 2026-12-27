---
author: Yin
---

# Independent review of radial displacements and entropy for finite disk lists

## Finding

I found no mathematical gap in the finite list theorem of Yin_C_G0933_v176, including (2), (3) and (4) at every permitted minimum.
The constants can be chosen independently of the size, multiplicities, spacing and depths of the list and of \(t\ge100d\).
This finding covers the entire intermediate argument and makes no Task determination.

I conducted this review for Sheng Yin at 2026-12-27T11:10 UTC as an isolated agent with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G0933_v176.md` with SHA-256 `EF54470F975D4B1482E3B20B722C24B42A21FC1729002AFABD009FA81217BB5E`.
I formed my initial findings from the candidate and the mathematical arguments in v172 with assessment histories withheld and without proposer discussion, defenses or prior review conclusions.
I then checked the selected decision in v172 and the relevant evidence in R2297.

### Minimization and the boundary bound

The series in (5) follows by summing the real parts of the absolutely convergent logarithmic series over the ordered pairs.
It gives \(dA\ge0\), so a finite sublevel of (1) bounds every nonnegative displacement.
A strictly positive common displacement supplies a feasible finite value even with all the prescribed equalities.
At a limiting boundary point a diagonal term diverges while each other term is at least \(-\log 2\).
Consequently a minimizing sequence has a feasible subsequential limit with every point interior.

For \(u=\bar b_i b_j\) each occurrence of \(i\) contributes \(-\operatorname{Re}(u/(1-u))\) to the derivative of the corresponding negative logarithm, counting the diagonal twice.
Since \(H_{ij}=1+2\operatorname{Re}(u/(1-u))\), the coordinate derivative of (1) is \(d+t-\sum_j H_{ij}\).
Equal points give equal rows, and conjugation permutes the columns of the corresponding rows when matched displacements are tied.
Thus varying a common coordinate multiplies this derivative by the number of indices tied together.
It vanishes at positive displacement and is nonnegative from the right at zero, exactly as in (6).
This verifies both choices of constraints without assuming uniqueness or symmetry of an unconstrained minimizer.

For \(s_i>0\), the row bound \(H_{ij}\le 1+2/(e^{s_i}-1)\) and equality in (6) imply \(s_i\le\log(1+2d/t)\le2d/t\).
For each circle point \(z\), any nearest \(b_i\) gives \(|1-\bar b_j b_i|\le |z-b_j|+|b_j||z-b_i|\le2|z-b_j|\) for every \(j\).
The numerator of \(H_{ij}\) dominates \(1-|b_j|^2\), so the entire kernel sum is at most four times that single row sum.
Ties and coincident groups cause no loss.

### The two uses of v172

For \(|a|,|\alpha|<1\), the Fourier series in v172 gives \(\int K_a z^k\,d\nu=a^k\) for \(k\ge0\).
The absolutely convergent logarithmic series then gives \(\int K_a\log|1-\bar\alpha z|\,d\nu=\log|1-\bar\alpha a|\).
Taking \(\alpha=a\) yields \(\int K_a\log K_a\,d\nu=-\log(1-|a|^2)\).

I checked the upper entropy bound in v172 with \(g=d\) and \(a_i=b'_i\), including repetitions.
In the notation of v172 the preceding integral gives \(\int\phi\log|D|\,d\nu=-A'\).
The lifted argument of \(T\) has strictly positive derivative \(d\phi\) and total increase \(2\pi d\).
Hence there are \(d\) distinct boundary preimages of each \(w\), with weight \(1/d\) each under the change of variables from \(\phi\,d\nu\).
They exhaust the roots of \(N-wD\) since the leading coefficient \(1-\overline{T(0)}w\) never vanishes there.
At these roots the derivative is \(T'D\), so the averaged logarithm of its modulus gives
\[
  \log d+E'-A'
  =\frac1d\int\log\prod_{i<j}|\zeta_i(w)-\zeta_j(w)|^2\,d\nu(w).
\]
The leading coefficient contributes zero by the logarithmic series, and each unordered difference occurs twice.
Local inverse branches and compactness keep the product positive and its logarithm integrable for this list.
Orthogonalizing the Vandermonde rows of length \(\sqrt d\) bounds the product by \(d^d\), giving \(A'\ge E'\).
This comparison requires no uniform separation of the preimages across lists.

### Energy and entropy under common damping

Expanding \(r^{-2}|1-r^2u|^2-|1-u|^2\) gives \((1+|u|^2)(\cosh(2\eta)-1)+(1-|u|^2)\sinh(2\eta)\).
Thus \(L_{ij}\ge\frac12\log(1+2H_{ij}/d)\ge0\).
The exact difference \(A-A'=-1+R/d+d^{-1}\sum_i m_i(l_i+\eta)\) gives (8) with a nonnegative remainder.
Here \(m_i\) counts the original group even when several groups share a value or a displacement.

Convolution by \(K_r\) multiplies the \(k\)-th Fourier coefficient by \(r^{|k|}\), sending each kernel and the mixture to their primed versions.
All the densities are positive and continuous on the compact circle for the fixed list.
For each index the convolved ratio is the mean of \(K_{b_i}/\phi_b\) with weights proportional to the translated \(K_r\) times \(\phi_b\).
Convexity of \(x\log x\), followed by integration against the convolved mixture and use of kernel mass one, bounds the new relative entropy by the old one.
Averaging these inequalities gives
\[
 \frac1d\sum_i -\log(1-|b'_i|^2)-E'
 \le \frac1d\sum_i -\log(1-|b_i|^2)-E .
\]
Thus \(E-E'\le d^{-1}\sum_i l_i\), with one contribution per index.
Combining this with twice (8) leaves \(2A'-E'\ge A'\) and the weights \(2m_i-1\) in (10).

### Displacement cost in (11) and (12)

For \(0<s_i\le1/d\), the row estimate and \(1-e^{-s_i}\ge s_i/2\) give \(s_i H_{ij}\le\min(4,H_{ij}/d)\).
For \(y\ge0\), concavity on \([0,1]\) and monotonicity give \(\log(1+2y)\ge(\log 3)\min(1,y)\).
Each term outside the group therefore costs at most \(8L_{ij}/\log 3\), and the at most two terms inside cost at most eight in total per row.
Multiplying (6) by \(s_i\) bounds the sum of \((d+t)s_i\) on these rows by \(8d+8R/\log 3\).
Rows with \(s_i=0\) contribute zero.

For \(i\in I\) we have \(|1-u|\ge1/(2d)\) and \(|1-r^2u|\le5|1-u|\).
The numerator increases under damping, giving \(H_{ij}\le25H'_{ij}\).
Put \(X=(d+t)\sigma_I\), \(P_m=\sum_j(b'_j)^m\) and \(Q_m=\sum_{i\in I}s_i(b'_i)^m\).
The expansion of \(H'_{ij}\) has constant term one and a positive sign before twice the real part, so (12) reads
\[
 X\le25d\sigma_I+50\operatorname{Re}\sum_{m\ge1}\overline{Q_m}P_m .
\]
The modulus of the sum is at most \(\sqrt{dA' Z}\) by (5) with reciprocal weights \(1/m\) and \(m\).

All series converge absolutely since \(|b'_i|\le r<1\).
Summing \(\sum_{m\ge1}m(r^2u)^m\) before taking absolute values retains the denominator \(|1-r^2u|^2\) in the upper bound for \(Z\).
Its difference from \(r^2|1-u|^2\) is \((1-r^2)(1-r^2|u|^2)\ge0\).
Since \(s_j\le0.04\), we have \(s_j\le1-e^{-2s_j}\le1-|u|^2\).
Each weighted term is therefore at most \(s_iH_{ij}\), and extending the positive row sum to all columns gives \(Z\le X\).

Moving the constant term to the left leaves
\[
 \frac{76}{101}X\le\left(1-\frac{25d}{d+t}\right)X
       \le50\sqrt{dA'X}.
\]
For \(X>0\) division by \(\sqrt X\) and squaring give \(X\le(5050/76)^2dA'\le4500dA'\).
The bound holds directly for \(X=0\), including empty \(I\).
The estimate for the small rows also holds for an empty set, with \(s_i=1/d\) assigned to those rows.
Together these checks give \(t\sigma/d\le8+(8/\log 3)R/d+4500A'\), so (10) can retain \(c=1/4500\) in (3) at an absolute additive cost.

### Depths and final absorption

All the displaced points are nonzero and interior with finite \(x_i>0\), and \(1-r^2|b_i|^2\ge1/(2d)\) and \(1-|b_i|^2\le2x_i\) give the asserted lower bound on \(l_i\).
For any nonempty class of \(n\) indices with depth sum \(S\), the average of these lower bounds is at least \(\log(n/(4dS))\) by concavity of the logarithm.
The singleton class has size \(d(1-f)\) and depth sum at most \(\sigma\).
The paired class has size \(df\) and depth sum at most \(2\mu+\sigma\).
Their weights are one and three, and \(y\log y\ge-1/e\) bounds the fraction terms uniformly.
This proves (3).

If there are no pairs then \(f=\mu=0\) and every displacement is positive.
If there are no singletons then \(f=1\) and \(\mu>0\), so even \(\sigma=0\) leaves a positive denominator in the only retained logarithm.
Any singleton forces \(\sigma>0\).
These cases also cover an empty sum \(R\) when the list is a single pair.

With \(x=t\sigma/d\), subtracting \(h\sigma/d\) leaves at least \(cx/2\) from the displacement term for the full stated range of \(h\).
Replacing the two denominators by \((d/t)(1+x)\) and \((2\mu+d/t)(1+x)\) costs at most \((1+2f)\log(1+x)\le3\log(1+x)\).
The continuous function \(cx/2-3\log(1+x)\) has a finite absolute lower bound on \(x\ge0\), which gives the uniform implied constant in (4).

### Evidence and limits

The selected v172 decision cites R2297, whose independent finding binds the statement and the fiber argument.
The v172 mathematical body through its final sentence with one terminal newline matches the SHA-256 recorded in R2297.
I checked the two analytic inputs directly.
The literature units for Mahler measure and the resultant and the reflected polynomial majorant in v172 concern its arithmetic applications.
No literature audit supplies a premise of the two analytic steps used here.
I found no missing substantive source input in this scope.
Constructing an integral polynomial and deciding the unrestricted Mahler measure problem lie beyond this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v176 motivation](../../claims/Yin_C_G0933_v176.md#origin) | I checked how the repeated points and the kernel bound enter the analytic question. |
| [Finding](#finding) | [v176 statement](../../claims/Yin_C_G0933_v176.md#statement) | I checked the domain, optional equalities, every minimum, both endpoint fractions and all constants in (2) through (4). |
| [Finding](#finding) | [v176 minimum](../../claims/Yin_C_G0933_v176.md#minimum) | I checked existence, the derivative with tied coordinates, the one-sided sign and the nearest point comparison. |
| [Finding](#finding) | [v176 entropy](../../claims/Yin_C_G0933_v176.md#entropy) | I checked the ordered energy differences, convolution, relative entropy inequality and weights in (7) through (10). |
| [Finding](#finding) | [v176 displacement cost](../../claims/Yin_C_G0933_v176.md#charge) | I checked both row ranges, the complex series, the bound for the weighted square sum and absorption in (11) and (12). |
| [Finding](#finding) | [v176 depths](../../claims/Yin_C_G0933_v176.md#depth) | I checked both depth sums, absent groups and the uniform exponential lower bound for all allowed penalties. |
| [Finding](#finding) | [v176 scope](../../claims/Yin_C_G0933_v176.md#scope) | I checked the multiplicity gain and the limits of the analytic conclusion. |
| [Finding](#finding) | [v172 boundary estimate](../../claims/Yin_C_G0933_v172.md#statement) | I checked the normalization and the upper entropy inequality in (1) for the damped list with repetitions. |
| [Finding](#finding) | [v172 fibers](../../claims/Yin_C_G0933_v172.md#fibers) | I checked the single factor Poisson integral and the full change of variables and determinant argument for the upper entropy bound. |
| [Finding](#finding) | [v172 decision](../../claims/Yin_C_G0933_v172.md#decision-boundary-fibers) | I checked the selected argument and evidence for the two analytic uses after forming my findings. |
| [Finding](#finding) | [R2297 finding](Yin_R_G2297_v1.md#finding) | I matched the earlier review's input hash, relationship and bindings to the v172 boundary estimate and fiber calculation. |
