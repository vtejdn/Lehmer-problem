---
author: Yin
---

# Independent review of radial cuts for integral cubic branches

## Finding

I found no unresolved mathematical gap in the full [statement and proof of C1033 v2](../../claims/Yin_C_G1033_v2.md#statement) under its stated hypotheses.
The exclusion for a single exterior root holds for every positive measure in that class.
The bounds for one sheet and for an affine hyperplane are necessary conditions on cubics satisfying (1) and the irreducibility hypothesis.
Existence of such cubics on shrinking records and a uniform gap for the unrestricted problem remain outside this conclusion.

I completed this review at 2027-01-01T16:08 UTC for Sheng Yin, the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I checked the entire working file, 438 lines and 29,309 bytes, with SHA-256 `653CFFED890EFDC7405A232EBAC5376B5A0677633FB43CC3A2F4FFCE56A04C1A`.
I received the fixed locator, digest, scope and instructions for independent review.
I formed my first findings from the candidate and the relevant mathematical arguments of its inputs with assessment histories withheld.
I then checked the applicable decisions, source evidence and earlier findings at the interfaces below.
I used no development discussion, author defense or prior verdict to form the initial findings.
This review makes no Claim or Task decision.

### Normalization and the record hypothesis

For a nonzero polynomial, removing the power of \(X\) at zero preserves the boundary modulus.
In Jensen's formula the interior corrections cancel the negative root logarithms in \(\log|P(0)|\) for the polynomial left after this removal.
Boundary zeros give integrable logarithms and contribute zero to the correction.
This leaves the logarithm of the absolute leading coefficient and all positive root logarithms with multiplicity, including the empty sum for a constant.
Den09 supplies the probability normalization and Hay59 (1.2) supplies the centered formula.

I checked the application of C933 v35 to strict degree records separately from the cubic hypotheses.
At total multiplicative measure at most two, the coefficient bounds \(2\binom ji\) in each degree \(j\) give a finite set and the constant two ensures attainment.
At a strict decrease below \(\log 2\), the leading coefficient has absolute value one, removal of a zero root is impossible and the nonzero constant coefficient has absolute value at most \(e^\mu<2\).
A proper factorization would give a lower-degree integer factor of positive measure at most the minimum.
The monic minimizer therefore meets Smyth's irreducibility and nonexceptional-root hypotheses, and eventually \(e^\mu<\theta_0\) gives \(P(X)=X^d P(1/X)\) and constant coefficient one.
For any degree drop to \(L=\mathbb Q(x^n)\), all extensions of each embedding of \(L\) to \(K=\mathbb Q(x)\) have the same modulus on \(x\).
For \(\gamma=N_{K/L}x\) and each embedding \(\tau\) of \(L\) this gives \(\sum_{\sigma\mid\tau}\log^+|\sigma x|=\log^+|\tau\gamma|\).
Consequently \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\), so the lower-degree unit \(\gamma\) contradicts strict decrease even at equality.
This proves the claimed all-power condition without assuming that a record supplies (1).

### Integral series and finite branch points

Degree preservation gives \(d\) distinct images for each exponent.
A common image would identify the two full conjugacy classes, impossible since their maximum moduli are \(R^2\) and \(R^4\) with \(R>1\).
Thus the \(2d\) zeros of \(D_0\) are simple and nonzero.
Dim19 Lemma 2.1 applies to the monic integral \(P\).
Its congruence survives reversing both degree-\(d\) polynomials, giving \(P_4-P_2\in4X\mathbb Z[X]\) in the convention of the candidate.
I checked the finite argument by applying \(s_4\equiv s_2\bmod 4\) to the products over each size of subset of the roots.
Newton's identities give this congruence since \(e_1^4\equiv e_1^2\) and \(2e_2^2\equiv-2e_2\bmod 4\) for integral elementary symmetric functions.

The recursions for \(J\) and \(Z\) determine successive integral coefficients since both have zero constant term and \(P_2(0)=U(0)=1\).
They give \(S^2=P_2P_4\) and \(Y_0=2Z\).
Division leaves \(Y^2+2ZY+4Z^2-U\), with half difference \(T\) satisfying \(T^2=U-3Z^2\).
The derivative at \(2Z\) is \(12Z^2-U\), so the discriminant and the value \(T(0)=1\) give \(T=BS/(U-12Z^2)\).
The denominator is an integral series unit.
This verifies all integrality assertions, the sign \(-2BS\) in (6) and the odd constant terms of the other two differences.

At a finite triple collision the missing quadratic term would force the common root to be zero and \(U,W\) to vanish together.
At every remaining collision the simple root splits off and the derivative of the cubic in \(Y\) evaluated at that root is a local unit.
The residual quadratic has discriminant of order \(2\operatorname{ord}B+\operatorname{ord}D_0\).
An even order yields two distinct holomorphic germs through the crossing.
An odd order gives a transposition, including at a common zero of \(B\) and \(D_0\).
This identifies all finite branch points and allows path transport by germs through coincidences of values.

### The least radial cut and monodromy

Inversion turns the proposed complement into a disk about zero with outward slits, or the slit finite plane when \(\rho=0\).
Starting every slit at its first branch point gives a radially contractible domain.
Local labeling and uniqueness on overlaps give path continuation there and homotopy invariance by subdivision.
The displaced paths can be narrowed inside disjoint sectors without changing their based permutations.

At the first point still cut on a ray, transport conjugates its based meridian to the generator in a punctured neighborhood.
Invariance of the transported germ gives single-valued continuation there.
Monicity bounds the roots locally, so the resulting puncture is removable also for polynomial expressions in several cubics.
The local function agrees on the connected disk cut outwards from that point, which identifies both banks of the slit.
Continuing this equality along compact subintervals up to the next branch point justifies each successive removal and the independence of the first obstruction from the approach side.
If a competing finite radial union omitted a moving endpoint outside the disk, a sufficiently narrow displaced path and small circuit would avoid its other rays and its shorter segment on this ray.
The same nontrivial continuation would then occur inside the proposed domain.
Endpoints of modulus at most \(\rho\) are already in the disk.
These observations prove minimality by inclusion at both limiting radii and throughout the stated interval.

A common fixed sheet would give an entire root at \(\rho=0\).
The bound \(|Y|^2\le |U|+2|W|\) where \(|Y|\ge1\) makes that root a polynomial by Cauchy's estimates, and its integral Taylor coefficients put it in \(\mathbb Z[X]\), contradicting irreducibility over \(\mathbb Q(X)\).
Two distinct transpositions therefore occur and generate \(S_3\).
Every sheet moves somewhere.
The product of two roots equals the square of the remaining root minus \(U\), and equality of distinct root squares would force an identically zero third root.
The three possible swaps each change a given ordered difference and reverse the Vandermonde sign.
Two different transpositions fixing a polynomial expression would fix it under the whole group, so gluing and polynomial growth would again give a polynomial.
Here omission of a meridian means invariance under its circuit.
An inner moving point can still be absent from the endpoint list because an outer moving point covers it.

### Hankel determinants and capacity

For a nonrational integral germ \(F\), the nonzero shifted series \(G=(F-F(0))/X\) is nonrational over \(\mathbb Q\).
BNZ22 Corollary 2.3 applies over this field with \(\Delta_{0,h-1}(G)=\Delta_h\).
I also checked the direct recurrence proof starting at \(n=0\).
The nonsingular leading block determines the monic \(Q\), and vanishing of every remaining moment would give a constant-coefficient recurrence for \(G\).
At the first nonzero moment \(q\), every mixed index is at most \(q-1\).
The monicity of \(Q\) gives zeros before the second block's anti-diagonal and the same nonzero moment on it.
The basis change is unit triangular, so \(\Delta_{q+1}\ne0\) yields strictly increasing nonsingular sizes.

For fixed \(t\), deformation to a large positively oriented circle extracts \(f_{j+1}\) from \(z^j F(1/z)\).
Expanding the two determinants and permuting the contour variables gives the squared Vandermonde and the factor \(1/h!\) of Andréief's identity, valid also for this complex density by finite expansion.
The maximum contributes \(h(h-1)\log D_h(\Gamma)\) to the logarithm with \(D_h\) the finite transfinite diameter.
The other terms divided by \(h^2\) tend to zero on a fixed contour.
The nonzero integer subsequence thus gives \(\operatorname{cap}\Gamma\ge1\).
For \(K=H_{e^{-t}}(A)\) the exterior is simply connected and \(K\) contains a disk of positive radius.
If its exterior map is \(\phi(w)=cw+O(1)\), then \(\phi(Rw)\) parametrizes the exterior of the image circle with leading coefficient \(Rc\).
Filling this curve preserves its finite diameters by the maximum modulus principle in each Vandermonde variable.
Thus \(R\downarrow1\) gives \(\operatorname{cap}K\ge1\).
At each fixed tuple size, maximizing tuples for the decreasing compacts have a subsequential limit in \(H_0(A)\) by compactness of \(H_1(A)\).
Passing next to arbitrarily large tuple sizes gives the same lower bound at radius zero.

After scaling by the common disk radius, \(z+1/z\) gives an interval of length \(2+e^v+e^{-v}\) for a single slit.
Its capacity is \(\cosh^2(v/2)\).
For the union, the Green function differences from the disk are nonnegative and harmonic across infinity on the common exterior.
On each boundary point a slit or disk supplies the full disk Green function in the sum of differences.
Regularity follows locally by comparison with the included disk or segment, including at a slit tip.
The minimum principle gives the upper bound by the sum of individual logarithmic increments as in SC2.
The length \(v=(t+\log|p|)_+\) includes every contracting tip exposed by shrinking the disk.
Integrating the bound for \(\tanh\) gives the quadratic in (2).
If \(b=0\), then \(a=0\) and its value is negative for small \(t>0\), including when \(k=0\).
Thus \(b,k>0\), and minimization at \(t=(2-a)_+/k\) yields \(kb\ge(2-a)_+^2\).

### The three sheets and the positive ray

The powered points have count \(2d\), total positive logarithm \(6\mu\) and square sum \(20E_2\).
A transposition moves just two labels, so the three selected lists have combined bounds \(4d,12\mu,40E_2\).
Summing (2) gives the displayed common-\(t\) bound.
Cauchy–Schwarz on the three separately minimized bounds gives \((6-12\mu)_+^2\le160dE_2\), with coefficient \(9/40\) after rescaling.

A nonreal root with a real second or fourth power would collide with its conjugate at that power.
Every real exterior root gives two distinct positive exterior points.
For the largest two such points the inverses are consecutive branch points from zero, even when the points come from different roots.
Since \(D_0(0)=1\) and its zeros are simple, \(D_0\) is negative between them.
Off the zeros of \(B\) this gives exactly one real root of the cubic.
At an intervening zero of \(B\) the simple root is real by conjugation and stays real on both sides by uniqueness, so it continues the same branch.
This also identifies the limiting real branch with the simple germ at each endpoint.
The sheet reaching the first simple germ therefore crosses both endpoints and both based meridians fix it.

At most two real powered logarithms can exceed \(4r_2\), and both would have to come from the largest real exterior modulus.
After the first two crossings the positive ray contributes at most one selected endpoint and hence at most \(16r_2^2\) to \(b_s\).
With no real exterior root the real contribution is zero for every sheet.
Using \(a_s\le6\mu\), \(k_s\le2d\) and \(b_s\le20E_{\rm nr}+16r_2^2\) in (2) gives the second inequality of (3).
A unique exterior root is real by conjugation and gives \(b_s=0\), impossible even when the positive part in (3) vanishes.
For a sole nonreal exterior pair, reflected paths give equal transpositions within each conjugate pair of powers since a transposition is its own inverse.
A common fixed label for both powers would likewise give \(b_s=0\).

### Energy and angular gaps

The selected set contains an exterior point, so \(K=H_0(A)\) contains a segment carrying normalized length of finite logarithmic energy.
Both \(K\) and \(E=H_1(A)\) consequently admit the equilibrium comparison of C855 v7.
In that comparison, truncation and maximizing tuples identify the minimum with minus the log capacity.
First variation gives the lower bound on mutual energy and the global upper bound on the equilibrium potential gives equality for every finite-energy probability supported on the compact.
Here \(\nu\) and \(\lambda\) are both supported on \(E\).
The circle potential is \(-\log\max(1,|z|)\), so all mutual energies are finite and the compact lower kernel bound gives absolute integrability.
The two differences from \(\omega\) have energies \(l-c\) and \(l\).
Positivity on mass-zero differences gives \(I(\nu-\lambda)\le(\sqrt{l-c}+\sqrt l)^2\le4l\).

The Dirichlet identity used in C345 v172 and C855 v10 applies to this compactly supported real difference of mass zero.
For radial smoothings the circle mean bounds the averaged kernels above by the original kernel and below uniformly on compact supports.
Absolute integrability and absence of diagonal mass give convergence of the mixed energies.
For smooth charges the potential and gradient decay at infinity as \(O(|z|^{-1})\) and \(O(|z|^{-2})\) by zero mass.
Integration by parts and the mixed limits therefore give the squared gradient norm \(2\pi I(\nu-\lambda)\).
Smoothing a compact Lipschitz test preserves the pairing in the limit and bounds its gradient norm by the original one.

The minimum defining \(\delta_A\) is bounded and \(1\)-Lipschitz.
The test function is supported in a compact annulus away from zero.
On the ray through \(p\) we have \(\delta_A(\arg p)\le(-\log|p|)_+\), so the test vanishes for \(u\le\log|p|\) and hence on the entire segment.
The area and gradient scaling cancel, leaving \(2\delta_A(1+|\delta_A'|^2)\) after radial integration.
The normalized cost is at most \(4M\), while the absolute pairing is \(M\).
Hence \(M^2\le16lM\), giving the asserted upper bound also at \(M=0\).
The unweighted nearest-direction distance integrates to \(g_j^2/4\) on each gap before normalization, including the single gap of length \(2\pi\).
It is bounded by \(\delta_A\), giving (4) with \(16l\le4b\).

### Simultaneous cubics

For a common meridian the coordinate transpositions act by \(v\mapsto2c_p-v\), an affine involution preserving \(V\).
Every coordinate takes at least two fixed-label values, so \(1\le r\le2d-1\) even with repetitions among the cubics.
The digits \(1+s\) distinguish all \(T_v(0)\).
The same integral polynomial \(Q\) in all three fiber sums makes only the chosen fiber have a nonzero constant term.
The involution permutes that fiber exactly when \(c_p\in L\), and otherwise transports the sum to a germ with a different constant term.
Some \(c_p\) lies outside \(L\) by affine spanning.
This proves nonrationality and supplies precisely the meridian test for \(A_L\), with no independence assumption on the cubics.
The gluing, determinant and angular arguments thus apply to every such hyperplane.
A proper affine span of the exterior labels would lie in a hyperplane with \(b(A_L)=0\).

Even with ties the first \(r\) labels in decreasing depth order lie in some hyperplane of \(V\).
It leaves at most \(2d-r\) selected points and square sum at most \(w_{r+1}(6\mu-rw_{r+1})\le9\mu^2/r\).
Since \(a(A_L)\le6\mu<2\) in (5), substitution gives \(r(2-6\mu)^2\le9(2d-r)\mu^2\).
Bounding \(2d-r\) by \(2d\) gives the second estimate.

### Source checks and limits

I checked the cited local public editions of Dim19, arXiv:1912.12545v1, pages 3–4 and 12–13, and BNZ22, arXiv:2205.02145v3, Section 2.2, pages 4–6.
I accept the classical transfinite diameter and exterior map identities at the indicated scope.
I used the recorded Den09, Hay59 and Smy71 inspections and the For19 attribution at the passages bound below.
The centered corollary in Hay59 supplies the signs independently of the display issue in its electronic Theorem 1.
The determinant expansion and recurrence were checked directly.
I found adequate evidence for these uses and performed no new whole-source proof audit.

I checked the relevant argument selections and earlier reviews only after reconstructing the deductions.
For C855 v7 I reproduced the R1530 digest by restoring the heading `## Statement` on line 11 of the proof prefix in memory.
For C855 v10 I reproduced the R1775 digest by omitting current lines 129–131 and 161, outside the test inequality.
For C933 v35 the first 438 lines match R1890 directly.
Each comparison ends at the final proof line with its newline, before the assessment separator.
The energy, test and record passages used here agree with the reviewed inputs.
The signed test requires neither a second expansion nor restrictions on the number of roots on the circle.
The dimension estimate concerns the actual fixed labels and supplies no construction of families with large affine span.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1033_v2.md#origin) | The question assumes the polynomial identity and leaves its construction open. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1033_v2.md#statement) | I checked the exact class of polynomials and cubics, all cut quantifiers, (2)–(5) and the one-root exclusion. |
| [Finding](#finding) | [Germs](../../claims/Yin_C_G1033_v2.md#germs) | I checked orbit separation, series recursions, (6) and all collision orders. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_G1033_v2.md#paths) | I checked transport, side choices, removal and necessity of slits, the generated group and stabilizers. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G1033_v2.md#capacity) | I checked the moment recurrence, contour and compact limits, common disk comparison and optimization. |
| [Finding](#finding) | [Real points](../../claims/Yin_C_G1033_v2.md#real) | I checked both constants in (3), the common sheet at the first two points and the unrestricted positive measure range of the exclusion. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G1033_v2.md#angles) | I checked absolute energies, (7), the logarithmic-coordinate test and the gap integral in (4). |
| [Finding](#finding) | [Hyperplanes](../../claims/Yin_C_G1033_v2.md#joint) | I checked the integral fiber sums, exact action, exterior span, ordered depths and both inequalities in (5). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1033_v2.md#limits) | I checked the source and hash comparisons, the conjugate-pair consequence and the conditional scope. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The selected contract identifies the unrestricted objective for this intermediate review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | The objective retains the leading coefficient and all degrees in both alternatives. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | The integral uses normalized Haar measure and natural logarithms. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The deduction keeps multiplicities and the leading coefficient after removing zero roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula (1.2) includes the boundary integrability needed for the root sum and circle potential. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Only the strict minima in (9), eventual reciprocity and all-power degree preservation enter the application. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on page 169 applies to the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The inspection of pages 169–175 separates the unused constant endpoint from the theorem. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | The common-modulus fibers and (17)–(18) give the lower-degree competitor used in C933. |
| [Finding](#finding) | [C858 v1](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | I checked the unrotated separation of the two powered orbits in the complete argument. |
| [Finding](#finding) | [Separation passage](../../claims/Yin_C_G0858_v1.md#the-actual-return-to-the-original-gap-is-still-missing) | The paragraph on power stability and distinct powered roots gives the comparison used before (6). |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Dim19 Lemma 2.1 gives the coefficient congruence for the reversed powers. |
| [Finding](#finding) | [C858 v1 Hankel convention](../../claims/Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | The field criterion applies to the series shifted by one coefficient. |
| [Finding](#finding) | [C855 v2 sources](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the capacity normalization from Section 3 of Dim19. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked SC1–SC2, SC6–SC7 and the integral sign choice preceding SC9. |
| [Finding](#finding) | [Single slit](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) | Scaling and the Joukowski map give the factor in SC1. |
| [Finding](#finding) | [Common disk](../../claims/Yin_C_G0855_v2.md#the-common-disk-makes-the-logarithmic-comparison-valid) | The Green function comparison gives SC2 on the common exterior. |
| [Finding](#finding) | [Contour estimate](../../claims/Yin_C_G0855_v2.md#the-capacity-bound-applies-to-the-same-shifted-hankel-determinants) | SC6–SC7 use precisely the shifted moments and the fixed-contour limit. |
| [Finding](#finding) | [Square root](../../claims/Yin_C_G0855_v2.md#return-to-the-integral-original-input-and-the-finite-place-budget) | The square root with constant term one is the sign used for the discriminant. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | The cited preprint identifies the two-determinant expansion on page 2, (1.7). |
| [Finding](#finding) | [C855 v6](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | The fixed-tuple proof of AC4 applies to the decreasing disk radii. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#energy) | I checked nonnegativity on mass-zero differences and the equilibrium equalities (5) for finite-energy probabilities. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | I checked the negative logarithmic kernel, the two differences from equilibrium and the Dirichlet normalization. |
| [Finding](#finding) | [C855 v10](../../claims/Yin_C_G0855_v10.md#cover) | The pairing estimate applies to a compact Lipschitz test and a finite-energy difference of mass zero. |
| [Finding](#finding) | [R1086 v1 sources](Yin_R_G1086_v1.md#original-source-checks-and-limits) | The inspected Dim19 passages cover the finite congruence and the classical capacity identities. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I compared the prior checks of the common disk and shifted contour at SC1–SC2 and SC6–SC7. |
| [Finding](#finding) | [R1074 v1](Yin_R_G1074_v1.md#hankel-all-place-whole) | The BNZ22 inspection checks the field and the order of the shifted determinant. |
| [Finding](#finding) | [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole) | I compared the finite symmetric-product argument for the modulo-four congruence. |
| [Finding](#finding) | [R1086 v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) | I compared the fixed-size maximizing tuples and the order of the limits in AC4. |
| [Finding](#finding) | [R1530 v1](Yin_R_G1530_v1.md#finding) | I checked the earlier digest and the scope of its verification of the signed comparison and (5). |
| [Finding](#finding) | [R0562 v172](Yin_R_G0562_v172.md#finding) | I checked the scope of the disk comparison and the signs of both energies. |
| [Finding](#finding) | [R1775 v1](Yin_R_G1775_v1.md#finding) | I checked the earlier digest and the smoothing argument for the signed Dirichlet test. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the proof prefix and the review of the record reduction in (9). |
| [Finding](#finding) | [R0515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | The self-review concerns the norm identity used in the strict degree argument. |
