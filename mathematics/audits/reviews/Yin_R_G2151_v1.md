---
author: Yin
---

# Backward differences at ordered scales in C933 v135

## Finding

At 2026-12-26T10:04 UTC I found the full [filter lemma](../../claims/Yin_C_G0933_v135.md#statement) and [operator corollary](../../claims/Yin_C_G0933_v135.md#operators) supported under their stated hypotheses.
The same choices satisfy (3)–(7) for all targets on a sufficiently late tail for each fixed \(\tau>0\).
The inverse bound is uniform in that precision, and suppression holds on every earlier group as required.
I found no unresolved mathematical or source issue in the argument.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed input, questions to check, original objective, assignment boundaries and startup facts.
I verified the entire working file `mathematics/claims/Yin_C_G0933_v135.md`, lines 1–434, 24,178 bytes, SHA-256 `849B50D49D2A5E812C3A616ED7C5AB0143D1775F7945D8ECECB64A5FEDD032BE`.
I formed my initial findings from this text and the relevant mathematical passages of its inputs before comparing the fixed decisions, earlier findings, bindings and source inspection records.
I used no development dialogue, author defense or proposed decomposition.
This is an intermediate mathematical review without formal verification or a Claim or Task decision.

### Normalization and the direction of the means

The monic convention counts every exterior depth once per occurrence, with natural logarithms and no degree divisor.
For \(P=X^sP_0\) the identity \(X^{s+k}\bmod P=X^s(X^k\bmod P_0)\) follows by division and the degree bound on the remainder.
For \(n>s\) the first \(s\) variables contribute the factor \((\int_{\mathbb T}\exp(\mu\cos(2\pi x))\,dx)^s\), independent of \(n\).
The law on the remaining variables is the original tilt for \(P_0\) at length \(n-s\), with exactly the same terminal lags once all queried indices are at least \(s\).
Here \(s\) is fixed in the length limit and removing zero roots leaves \(\mu\) and every exterior occurrence unchanged.

The v90 integral at \(a=\mu\) is \(e^{-n\mu}Z_n\).
Its nonnegative Fourier weights select zero residues in the quotient, and two such residues concatenate to zero after multiplying the second word by \(X^n\).
This gives supermultiplicativity and the length limit by division into fixed blocks with bounded remainder, without a uniform bound on the exterior count.
For \(P_0\) the transpose of multiplication by \(X\) is onto on the torus by its nonzero determinant.
Thus all indices can shift together before adding a left field.
A signed filter still defines an integral character.
In the two-copy calculation substitution of \(x+y,x-y\) preserves Haar probability and each cosine difference becomes a product of two sines times \(-2\).
Expanding \(\exp(2\sum_j t_j\cos\psi_j(x)\cos\psi_j(y))\) for \(t_j\ge0\) gives a sum of squares in the covariance numerator, with absolute convergence at finite length.
Differentiating a mean in a field gives this nonnegative covariance.
The means are nonnegative by the constant coefficient expansion.
Adding on the left therefore gives bounded increasing finite means at fixed lag, while adding on the right increases the lag with the start held fixed.
In particular \(M_F\) is nondecreasing, and integrating the last field bounds each log increment by \(\mu M_1(0)\), giving \(M_1(0)\ge p_P(\mu)/\mu\).

For a previous product \(F\) supported in \([0,b]\), put \(T=T_j\) and start at \(n-1-b-T\).
A single translate has lag \(b+T-U_j\ge b\).
In the squared modulus of the average of the phase exponentials, the pair \(u,u'\) gives the cosine for \((X^{|u-u'|}-1)F\) at lag \(b+T-\min(u,u')\).
This lag is at least \(b+|u-u'|\) and at most \(b+T\).
Writing \(a=|U_j-U'_j|\) and \(w=\min(U_j,U'_j)\), lag monotonicity and the second moment inequality in that order give
\[
  \mathbb E M_{(X^a-1)F}(b+T)
  \ge \mathbb E M_{(X^a-1)F}(b+T-w)
  \ge \big(\mathbb E M_F(b+T-U_j)\big)^2
  \ge M_F(b)^2 .
\]
The sums over choices are finite before the input changes.
Conditioning successively with deterministic \(b\) equal to the sum of previous ranges and applying convexity gives an expected mean of at least \(c^{2^{q_i}}\) at \(\sum_{j<i}T_j\le t_i\), hence also at \(t_i\).
A zero step gives the zero polynomial of mean one at this stage.
No field adjustment or conditioning on phase success precedes this estimate.

### Uniformity and mixed sums

The parameters \(c_*,R,\kappa\) depend only on \(p,c,\eta\), while \(\rho,D_0,H,Q\) depend only on \(B,\eta\).
Only then does (8) use \(\tau\) to choose \(\lambda\), with \(\delta=\lambda/r\) fixed throughout the input limit.
For \(j<i\), coordinate differences have size at most \(\lfloor\delta N_{jv}\rfloor\) even after a common sign change.
Thus \(a_{ij}\le T_j\le\lambda L_j\) and the phase error on \(A_j\) is at most \(r_j\delta B\le B\lambda\).
The depth bound on an arc through a root gives \(a_{ij}d_\beta\le B\lambda\).
Its own factor at either argument in (4) costs at most \((1+2\pi)B\lambda\), the others at most two each, giving (4) by (8).
Integrality gives the floor in (3), and multiplying the binomials bounds the absolute coefficient sum by \(2^{q_i}\) even with coincident exponents.

For fixed nonzero \(\ell\) and fixed \(\alpha>0\) in (11), a product of moduli in \([0,1]\) at least \(\alpha\) forces every coordinate modulus to be at least \(\alpha\).
The geometric sum with \(M+1\ge\delta N_{jv}\) gives the claimed phase bound, including integral phases by direct inspection.
For a nonempty exceptional multiset, the radius \(1/L_i\) arcs have weighted integral \(2D(E)/L_i\) and weighted overlap at most \(2B/L_i\) by covering the possible centers by two arcs.
Thus \(|W|\ge D(E)/B\) with repeated occurrences counted.
Thickening costs at most \(1/N_{iv}\) on the target and \(|\ell|/N_{jv}\) on the other group since \(L_j\le L_i\).
This is valid at ties and at unbounded scale ratios.

With the stated \(u\) the two sums of phase errors total at most \(1/6\).
For each distinct frequency in \(\mathcal H\) the corresponding Fourier coefficient of the normalized indicator of \(W\) has real part at least \(1/2\).
The normalized indicator has squared norm \(1/|W|\), giving \(|\mathcal H|\le4/|W|\) by finite orthogonal projection.
The shorter coordinate interval has at least \(uN\) integers, so at most \(\lceil3/u\rceil^{2r}\) translates suffice after taking both images and adding.
For each fixed representation \(w=x+y\), addition recovers \(w\) from \((x-z,z+y)\) and then \(x-z\) recovers \(z\).
Using symmetry, the injection with \(z\in\ell\cdot P_j\) gives
\[
 |P_i+P_j|\,|\ell\cdot P_j|
 \le |P_i+\ell\cdot P_j|\,|\ell\cdot P_j+P_j| .
\]
Dilation preserves cardinality even for negative \(\ell\), and the enlarged box has at most \((1+|\ell|)^r|P_j|\) labels by properness at the original widths.
No properness of the sum or enlarged box is needed.
Hence (11) follows since \(\sigma_i|P_i+P_j|\to\infty\), and the empty case costs zero.
The bound may deteriorate with \(\alpha,\ell,\delta\), so the input threshold can depend on \(\tau\).
Taking the upper limit before \(\alpha\downarrow0\) proves (10) at every fixed frequency needed here.

### Simultaneous choice and reversal

Counting pairs of indices in the normalized square gives the constant coefficient \(1/R\) and coefficients \((R-|\ell|)/R^2\) for the other frequencies with \(|\ell|<R\).
On the small arc the real part before squaring is at least \(1/\sqrt2\).
Evenness removes the absolute value of the time difference and independence squares the Fourier modulus.
Since \(R\) is fixed and these squares are bounded by the moduli in (10), the weighted probability of a failed test is at most \(2/R+o(1)\).
The union bound costs at most \(2q_i/R+o(1)\le\eta c_*/16+o(1)\) in expected lost fraction.
Eventually Markov's inequality gives failure probability at most \(c_*/4\) for loss greater than \(\eta/2\).
By (12) and the upper bound one, the probability of the required mean is at least \(c_i/(2-c_i)\ge c_*/2\).
The intersection of the two success events therefore has probability at least \(c_*/4\) without independence between the two tests.

The retained \(G_i\) is symmetric and has positive depth, ruling out every zero step.
The chord on it exceeds \(1/(2R)\), and \(|1-s|\le |1-sz|\) for \(s\ge0,\ |z|=1\) gives \(|1-sz|\ge |1-z|/2\) at both radial arguments.
Multiplication proves (5).
For \(i=1\), including \(p=1\), the empty product has degree and lag zero and uses the endpoint mean.
There are finitely many targets under the same original tilt, and suppression on each earlier \(A_j\) holds for every draw.
Thus the successful choices coexist.

The degree is now the actual sum \(m_i\), and reversal gives \(f_{i,m_i-v}=(-1)^{q_i}f_{iv}\).
Replacing \(v\) by \(m_i-v\) in the backward phase gives a forward start at \(n-1-k-m_i\) with this common sign, which disappears under cosine.
The correct mean is \(M_{F_i}(k+m_i)\ge M_{F_i}(t_i)\) for every fixed \(k\ge t_i-m_i\) on that input.
This comparison uses neither time reversal of the law nor a simultaneous length and lag limit.
The polynomial identity also gives the radial factor \(e^{-m_i d_\beta}\) in the comparison with the forward value.

### Retention and the whole past

For each integral \(L_i\), the translated grid and its reflection cost at most \(2L_i\cdot 2\eta/(8L_i)=\eta/2\) in removal probability per angle.
The additional depth loss can therefore be kept at most \(\eta\sigma_i/2\) on \(G_i\), leaving at least \((1-\eta)\sigma_i\) in each \(B_i\).
The original grid bounds each component length by \(1/L_i\) and each intervening open component contains a removed arc of length \(\rho/L_i\), including when cuts overlap.
This works across zero and with singleton or reflection-fixed components.
Each component inherits the depth upper bound from \(A_i\).
The lists are fixed once, with all retained occurrences of a given root in one arc of its group.

For v128 take \(C=1,\ b=B,\ L=L_j\), with gap \(\rho/L_j\).
All \(L_j\) tend to infinity because the widths do and the step generators are positive integers.
In a nonempty cluster the triangular shift has diagonal \(\beta^{-1}\) and the deletion defect is the rank-one evaluation form.
If the cluster depth is \(d\), the squared Hilbert–Schmidt norm of the strict upper part in unitary triangular form is at most \(e^{-2d}-1+2d\le2d^2\).
The diagonal error after midpoint modulation is at most \((\pi+B)/L_j\).
This gives \(D_0\) independently of polynomial orders, including arbitrarily small individual depths.

I checked the explicit majorant constant separately.
For \(g=(t+1)(2-t)/2\) on the support, \(0\le g\le9/8,\ |g'|\le3/2\) and \((g^3)''=6g(g')^2-3g^2\), of modulus less than 20.
The first two derivatives extend continuously by zero.
There are at most \(3M+1\) samples on the support, giving total mass at most \(6M\), and at most \(3M+3\) second differences of size at most \(20/M^2\).
Writing \(y=M\|x\|_{\mathbb T}\), the bounds \(6M\) for \(y\le1\) and \(120M/(16y^2)\) for \(y>1\) both give \(32M/(1+y)^2\).
Summing on both sides of each center and using the block estimate of v128 gives \(U^2=32(1+2/\rho)(1+4D_0)^2\) as an admissible upper constant.

For the inverse comparison the divided derivative kernels at \(1/\bar\beta\) account for every retained order.
The complementary Blaschke products give zero off-diagonal compressions and a second synthesis map of norm at most \(U\) by isometric reversal.
The absolute determinant on each diagonal block counts every cross-arc pair with multiplicity.
By v128 (15)–(16) its negative logarithm is at most \((B/L_j)^2(4L_j^2/\rho^2)/2\).
A contraction has smallest singular value at least its absolute determinant, so (17) gives inverse synthesis norm at most \(U\exp(2B^2/\rho^2)\).
Thus \(\|\mathcal S_j\|\|\mathcal S_j^{-1}\|\le U^2\exp(2B^2/\rho^2)=Q\).
This controls the full counting norm on the half-line without requiring orthogonality of different clusters or estimates on coordinates within one cluster.

### Inversion, attenuation and scope

The midpoint-to-angle change adds at most \(\pi/L_j\), so telescoping powers of contractions gives (14) with \(H=D_0+\pi\).
On a target arc every step satisfies \(a_{ij}/L_i\le\lambda\).
The lower bound per factor is at least \(1/(2R)-H\lambda\ge3/(8R)\), giving invertibility and inverse norm at most \(4R\) in finite dimension.
Taking the product, the external direct sum and then one conjugation by synthesis gives \(Q(4R)^{q_i}\le Q/\kappa\).

On an earlier arc of \(B_j\), only \(a_{ij}\) needs a length comparison with \(L_j\).
Its factor costs at most \((H+2\pi B)\lambda\).
Every other factor costs at most two by deletion, even if its length divided by \(L_j\) diverges.
One conjugation gives \(Q2^{q_i-1}(H+2\pi B)\lambda\le\tau\), and deletion on the whole past gives the separate \(2^{q_i}\) bound for all \(i,j\).
Coefficient conjugation preserves the whole space and interchanges reflected components.
The real polynomials and the target inverses commute with this conjugation, hence restrict with the same bounds to the real counting norm, including on paired arcs.

The shifts are invertible since their triangular blocks have nonzero diagonal.
Thus \(S_j^{-(t-v)}=S_j^{-t}S_j^v\) gives exactly the ordering in (6) for the displayed linear combination of \(Y_{t-v}\).
There is no uniform forward suppression estimate here, nor a smallness requirement for later groups.
The centered phase bounds are hypotheses stronger than allowing the two translates in v129.
The proof assumes the groups and their mixed growth.
It establishes no joint pressure estimate or conclusion for unrestricted integer polynomials.

### Evidence and limits

I checked the selected proved decisions and the corresponding independent findings below only for the indicated interfaces.
The pre-assessment texts of v90, v107, v119, v121, v128 and v129 match the respective recorded SHA-256 digests.
For v130 I reproduced the digest in R2146 by substituting the recorded former heading in the bytes used for comparison, leaving the grid passage unchanged.
The task and strategy references in v135 give context only.

I checked the source uses against the local inspection records without reopening the originals or auditing the external proofs.
Smy08 supplies the monic specialization of the multiplicity formula.
Tao08 identifies the finite triangle inequality proved by injection here.
The formula in Tao10 is divided by its value \(R\) at zero, and the reported objection to a Lipschitz approximation rate has no bearing on the finite expansion.
I found these records sufficient for their stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v135.md#origin) | Centered progression assumption and distinction from the earlier setting. |
| [Finding](#finding) | [Filter lemma](../../claims/Yin_C_G0933_v135.md#statement) | Full normalization, zero-root reduction, (1)–(2), order of quantifiers and simultaneous conclusions (3)–(6). |
| [Finding](#finding) | [Operator corollary](../../claims/Yin_C_G0933_v135.md#operators) | Retained multiplicities, real past, norm, constants, (7) and the all-pairs bound. |
| [Finding](#finding) | [Time differences](../../claims/Yin_C_G0933_v135.md#steps) | Choice (8), integer ranges, both estimates in (9) and pointwise suppression. |
| [Finding](#finding) | [Mixed sums](../../claims/Yin_C_G0933_v135.md#overlap) | Exceptional depth, thickening, finite projection, covering, dilation and limits in (10)–(11). |
| [Finding](#finding) | [Target selection](../../claims/Yin_C_G0933_v135.md#choice) | Weighted phase test, loss probability, nonzero steps, symmetry and all three arguments in (5). |
| [Finding](#finding) | [Means and reversal](../../claims/Yin_C_G0933_v135.md#means) | Conditional iteration (12), common successful choices, actual degree, backward lag and radial identity. |
| [Finding](#finding) | [Separated arcs](../../claims/Yin_C_G0933_v135.md#arcs) | Relative depth loss, reflected grid and one retained list per group. |
| [Finding](#finding) | [Whole past](../../claims/Yin_C_G0933_v135.md#comparison) | Explicit majorant, synthesis in (13), cluster shift and telescoping (14). |
| [Finding](#finding) | [Filtered operators](../../claims/Yin_C_G0933_v135.md#backward) | Inversion on the target, attenuation for every earlier group and restriction to real sequences. |
| [Finding](#finding) | [Orientation](../../claims/Yin_C_G0933_v135.md#scope) | Integral time identity, limits of the forward argument and scope of the hypotheses. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithm of the monic product, with all exterior occurrences. |
| [Finding](#finding) | [Tao08](../literature/Tao08/readme.md#triangle) | Revised preprint v3, p. 5, Lemma 3.2, finite additive specialization. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | Proof of Proposition 9, one-dimensional kernel and multiplier only. |
| [Finding](#finding) | [v90 integral](../../claims/Yin_C_G0933_v90.md#statement) | Normalized integral convention and scope of the exterior count restriction. |
| [Finding](#finding) | [v90 length limit](../../claims/Yin_C_G0933_v90.md#elementary) | Nonnegative Fourier expansion and concatenation at fixed input. |
| [Finding](#finding) | [v107 integral](../../claims/Yin_C_G0933_v107.md#statement) | Sign relating the pressure to the normalized integral. |
| [Finding](#finding) | [v107 real past](../../claims/Yin_C_G0933_v107.md#distribution) | Counting norm, conjugate coefficients, multiplicities and lag zero. |
| [Finding](#finding) | [v107 endpoint](../../claims/Yin_C_G0933_v107.md#profile) | Covariance sign, Haar extension and last-field integration. |
| [Finding](#finding) | [v119 pressure](../../claims/Yin_C_G0933_v119.md#statement) | Ascending columns, original torus and length limit at fixed input. |
| [Finding](#finding) | [v121 conventions](../../claims/Yin_C_G0933_v121.md#statement) | Original tilt, padded filters, lag definition and scope of the earlier separated-label theorem. |
| [Finding](#finding) | [v121 differences](../../claims/Yin_C_G0933_v121.md#means) | Nonnegative integral-character means, lag monotonicity, endpoint and (5) with arbitrary finite laws. |
| [Finding](#finding) | [v121 phase test](../../claims/Yin_C_G0933_v121.md#separate) | Normalized kernel and independent difference as adapted to depth weights. |
| [Finding](#finding) | [v121 choice](../../claims/Yin_C_G0933_v121.md#choice) | Intersection of success events and separate choices under a common law. |
| [Finding](#finding) | [v128 comparison](../../claims/Yin_C_G0933_v128.md#statement) | Arc hypotheses, external direct sum and constants in (1)–(2). |
| [Finding](#finding) | [v128 shift](../../claims/Yin_C_G0933_v128.md#shift) | Triangular action, defect, inversion and midpoint estimate (3)–(5). |
| [Finding](#finding) | [v128 majorant](../../claims/Yin_C_G0933_v128.md#sieve) | Second differences and separated row sums in (6)–(7). |
| [Finding](#finding) | [v128 upper bound](../../claims/Yin_C_G0933_v128.md#upper) | Block estimate and dependence of \(U\) in (8). |
| [Finding](#finding) | [v128 disk nodes](../../claims/Yin_C_G0933_v128.md#model) | Past coefficients and isometric multipliers used in the inverse bound. |
| [Finding](#finding) | [v128 derivative kernels](../../claims/Yin_C_G0933_v128.md#kernels) | Jet orders and orthogonal complement in (9)–(10). |
| [Finding](#finding) | [v128 complementary products](../../claims/Yin_C_G0933_v128.md#reversal) | Isometric reversal, off-diagonal orthogonality and (12). |
| [Finding](#finding) | [v128 determinant](../../claims/Yin_C_G0933_v128.md#compression) | Multiplicities of cross-arc pairs in (13)–(14). |
| [Finding](#finding) | [v128 spacing](../../claims/Yin_C_G0933_v128.md#packing) | Depth-weighted determinant bound via (15)–(16) and contraction. |
| [Finding](#finding) | [v128 inverse](../../claims/Yin_C_G0933_v128.md#duality) | Block adjoint identity and inverse synthesis norm in (17). |
| [Finding](#finding) | [v128 real spaces](../../claims/Yin_C_G0933_v128.md#real) | Fixed and reflected clusters with the same whole-past norm. |
| [Finding](#finding) | [v129 progressions](../../claims/Yin_C_G0933_v129.md#statement) | Proper boxes and local depth bounds in (2)–(3), with centering assumed in v135. |
| [Finding](#finding) | [v129 projection](../../claims/Yin_C_G0933_v129.md#projection) | Finite orthogonal projection onto distinct circle characters only. |
| [Finding](#finding) | [v130 grid](../../claims/Yin_C_G0933_v130.md#groups) | Reflected grid and counting-space convention, with the loss evaluated anew per group. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Normalized integral and elementary length limit only. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage checked for normalized integral and elementary length limit only. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Past definition, field monotonicity and endpoint estimate. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Independent coverage checked for past definition, field monotonicity and endpoint estimate. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Full torus, sign and pressure conventions only. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | Independent coverage checked for full torus, sign and pressure conventions only. |
| [Finding](#finding) | [v121 decision](../../claims/Yin_C_G0933_v121.md#decision-separation-by-differences) | Difference means, phase test and simultaneous choice only. |
| [Finding](#finding) | [R2137](Yin_R_G2137_v1.md#finding) | Independent coverage checked for difference means, phase test and simultaneous choice only. |
| [Finding](#finding) | [v128 decision](../../claims/Yin_C_G0933_v128.md#decision-norms-of-angular-clusters) | Complex comparison, shift, synthesis constants and real restriction. |
| [Finding](#finding) | [R2144](Yin_R_G2144_v1.md#finding) | Independent comparison, shift, abstract majorant and real form, with the numerical 32 checked here. |
| [Finding](#finding) | [v129 decision](../../claims/Yin_C_G0933_v129.md#decision-large-fourth-moment-on-the-whole-past) | Progression hypotheses, translated conclusion and finite projection. |
| [Finding](#finding) | [R2145](Yin_R_G2145_v1.md#finding) | Independent coverage checked for progression hypotheses, translated conclusion and finite projection. |
| [Finding](#finding) | [v130 decision](../../claims/Yin_C_G0933_v130.md#decision-recovery-on-a-bohr-neighborhood) | Reflected grid and whole-past convention only. |
| [Finding](#finding) | [R2146](Yin_R_G2146_v1.md#finding) | Independent coverage checked for reflected grid and whole-past convention only. |
