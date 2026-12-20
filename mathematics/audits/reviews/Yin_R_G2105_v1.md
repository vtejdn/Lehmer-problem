---
author: Yin
---

# Independent review of mean square arc counts and angular differences in C147 v282

## Finding

At 2026-12-20T22:52 UTC I found both assertions of [C147 v282](../../claims/Yin_C_G0147_v282.md#statement) supported, including arbitrary deletions of vanishing mass followed by renormalization.
I found no proof gap or unresolved mathematical input at the stated conditional scope.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context with no role in the development or repair of this proof.
I checked the entire 221-line working file before any later decision, with SHA-256 `56D5D857598077E8C39A4F179F3FF99E8789FC8D9A6F2D3039BC285975141FF1`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before reading prior assessments or review findings.
I then checked the applicable selections, review relationships, bindings and source records.
The strategy reference is background only and was outside the inspection.

### Hypotheses and the estimates carried into the proof

The unit norm gives \(\sum_i\lambda_i=0\), hence \(\sum_i|\lambda_i|=2\mu\) with the total natural logarithm of the monic minimal polynomial.
If \(\mu=0\), all positive powers would be roots of monic integral polynomials of degree \(d\) with coefficients bounded by \(2^d\), contradicting nontorsion.
The coefficient bound \(2^d e^\mu\) for the original polynomial also forces \(d\to\infty\) along the assumed sequence.
Thus the logarithms and positive depths are used eventually with \(0<\mu<e^{-1}\), \(L\to\infty\) and \(U\to0\).

The degree hypothesis gives \(d\) simple roots at each power, so the measure at exponent \(a\) is \(a\mu\) and distinct exponents give coprime monic polynomials.
The determinant of the integral change of power basis is the quotient of the two Vandermonde determinants, giving the squared index factor in the discriminant.
For prime \(p\) the elementary symmetric functions yield \(P_p\equiv P_1\bmod p\) on the full lists.
The nonzero algebraic integer \(P_p(\alpha)/p\) then has absolute norm at least one, so the absolute resultant is at least \(p^d\).
These facts give the nonnegative arithmetic remainder used in v272.

At \(\rho=1\) the weights and depths in v272 agree with v282, including the zero weight at a possible cutoff prime.
Write \(B=\log d\), \(H=\sum_a a c_a\) and \(N=\sum_a c_a^2\).
The assumed limit gives \(t B/\log B\to(9/4)^{1/3}\), hence \(L\sim3\log B\) and \(B\sim(3/4)T^2 L/t\).
With \(Z/\log Z\sim3/(2t^2)\), the integrals of \(3(T-y)/2\), its product with \(y\) and its square on \([0,T]\) are \(3T^2/4,1/9,1/3\).
The prime sums thus give \(C\sim9T^2/(8t)\), \(H\sim L/(6\mu)\) and \(N\to3/2\).
In v272 (4) the difference \(2\sum_p c_p\log p-(2\mu+dv)CH\) is asymptotic to \(9T^2L/(8t)\sim NB\), while \(N\log(2/(dv))=o(B)\).

In that comparison the off-diagonal depth cost extends to the full square at cost at most \(dvCH\) after division by \(d\).
The diagonal of the maxima sums to zero by the unit norm, so \(\max(x,y)=x^++y^+-J(x,y)\) retains the full same-sign term.
Summing the logarithms of the ordered distances gives the log absolute discriminants and twice the sum of the log absolute resultants over unordered exponent pairs.
The kernel decomposition in v272 (7) gives a nonnegative form at each frequency, including repeated and zero logarithmic radii.
Consequently v272 (6) supplies both \(\mathcal E/d=o(B)\) and \(\mathcal J=o(B)\).
The first is the full energy with both radii, which is essential here.

The weights \(m_A\) sum to one, and summing over ordered pairs cancels the imaginary terms.
Thus \(E=\mathcal E/(dC)^2=o(U)\) because \(B/(dC^2)\asymp U\).
Also \(\sum_A m_A|x_A|=2\mu H/(dC)=O(U)\) and \(s_*/U\le T/L\) eventually, proving (3).

I checked the additional input v273 (8) for the actual angles and the same probability arclength.
Its normalized sum of \(J\) is \(\mathcal J/(dC^2)=o(U)\), so either sign tail above \(\eta U\) has vanishing mass for fixed \(\eta>0\) by pairing that tail with itself.
The linear interpolants therefore have central mass tending to one and bounded first absolute moment in the mesh index.
In v273 (15) the derivative and value costs are \(4/U\) and \(U\), so the arc multiplier bounded by \(\min(1,1/(ku))\) gives summed variance at most \((4+c^{-2})E/U=o(1)\).
Enlargement by \(\sqrt{Us_*}=o(U)\), capped at \(\pi\), captures all but \(o(1)\) of the smoothed mass of each included label.
Subtracting the common squared means after the one-sided comparison costs \(o(1)\) since their sum is at most one.
The central part converges in mean square and the tail split in v273 gives \(R^{3/2}\ll\sqrt{AW}\) with \(\int A=o(1)\) and \(\int W=O(1)\), including the zero tail.
This verifies precisely the uniform \(L^{3/2}\) input used in v282.

### The cylinder inequality

The two geometric series give the displayed disk kernel at radius \(e^{-s}\) with constant coefficient one.
All label sums are finite at a fixed input and the positive depths give absolute convergence, even though no fixed positive lower bound on depth is available along the sequence.
The zero Fourier mode cancels because the two probabilities have the same radial marginal.
The negative modes of the translated kernels contribute \(\sum_A z_{A,k}f_k(x_A)\) for \(k>0\), with the other modes giving the conjugates.

A finite continuous piecewise affine test is Lipschitz on the cylinder and its angular sections are periodic.
Bounded difference quotients and differentiation off the finitely many edges give \(f'_k\) almost everywhere as the coefficient of \(\partial_x f\), and angular integration by parts gives \(\mathrm i k f_k\).
Each \(f_k\) is absolutely continuous on bounded intervals, sufficient for integration by parts between the nodes of \(g\).
The negative derivative jump contributes \(2k\) times the sum of coefficients at the node, including all coincidences.
Testing with \(\bar g\) gives squared energy \(2kQ_k\) since the boundary terms at infinity vanish.
Cauchy–Schwarz therefore bounds the squared pairing by \(Q_k D_k/(2k)\), where \(D_k=\int (|f'_k|^2+k^2|f_k|^2)\,dx\).
For real \(f\), orthogonal projection of the two derivatives onto both signs of finitely many modes and passage to the increasing limit give \(2\sum_{k\ge1}D_k\le\int|\nabla f|^2\,d\sigma\,dx\).
Squaring twice the real part and applying Cauchy–Schwarz over the positive modes gives at most \(4(E/2)\sum_{k\ge1}D_k\), verifying the constant in (4).

### Heavily occupied intervals and the second moment

The partition has at least two intervals of lengths in \([u,2u]\), and the half-open convention assigns each label once.
For a heavy interval write \(b=b_I\), \(h=h_I\).
Here \(0<32u<b\le1\) and \(h\ge b\), also when \(H_I=0\).
The support has radial length at most \(4h\) and angular width at most \(b/2\), so the slopes \(b/h\) and \(8\) give energy at most \((b^3/h+64bh)/\pi\).
The finite maximum is an admissible test since a common polygonal subdivision and the affine equality lines suffice to partition the cylinder.
On ties of positive area the active affine gradients agree almost everywhere.
Thus the energies sum to an upper bound even with overlap, and \(b^3/h\le b^2\), \(bh\le b^2+2H_I\) prove (5).

The angular width gives \(\int f\,d\Lambda_0\le S/(4\pi)\).
Mass at most \(H_I/h\le b/2\) can be outside the radial plateau.
For \(s\le1\) the Poisson numerator is at most \(2s\) and the denominator dominates a constant times \(|\theta|_{2\pi}^2\).
Integration outside radius \(b/16\) therefore costs \(O(s_*/b)=o(1)\) uniformly since \(b>32cU\).
The retained angular mass lies within \(u+b/16<3b/32<b/8\) of the midpoint.
Disjoint label sets and the pointwise maximum thus give at least \(b^2/4\) per heavy interval in \(\int f\,d\Lambda\) eventually.
The difference is at least \((1-1/\pi)S/4\), so \(r=S/U\) satisfies \(r^2\ll(E/U)(r+1)\).
This forces \(r=o(1)\) uniformly for fixed \(c\), including the empty heavy set.

An arc of length \(2u\) meets at most four intervals even counting endpoint contacts, and a given interval can be met only on a set of centers of length at most \(4u\).
The same bounds hold across the angular seam and for the whole circle.
Consequently \(\|G_u\|_2^2\le8\pi S/u=o(1)\) and \(0\le F_u-G_u\le128\pi\).
The heavy part also tends to zero in \(L^{3/2}\) on this probability space.
By v273 (8) the centered light part tends to zero in \(L^{3/2}\), and its squared \(L^2\) norm is bounded by \(\sqrt{128\pi+1}\) times its absolute \(3/2\) moment.
Adding back the heavy part proves (1).

A deleted mass \(\delta=o(1)\) gives \(\int R_u\,d\sigma=\delta\) since every closed arc of radius \(u\) has arclength probability \(u/\pi\).
The split at \(F_u=2\) gives \(\|R_u\|_2^2\le2\delta+4\|F_u-1\|_2^2\), uniformly and independently of the choice of labels.
The remaining mass \(1-\delta\) tends to one, and the original orbit alone has mass \(1/C=o(1)\).

### Difference law and limits

For independent draws \(X,Y\) from the chosen probability, substituting \(w=X-\theta\) in the angular integral and using evenness gives the convolution at \(X-Y-\psi\).
This includes the diagonal pairs and any coincident angles.
Both counts have mean one, so the error is bounded by \(\|F_a-1\|_2\|F_b-1\|_2\), independently of the shift.
For fixed \(0<\epsilon<1/2\) all radii used in (1) are at least \(\epsilon cU\).
At \(b=\epsilon u\) and \(a=u-b\) the convolution is supported in the closed radius-\(u\) arc and bounded above by \(\pi/a\), giving the factor \(1-\epsilon\) in the lower bound.
For \(a=u+b\le\pi\), the circle triangle inequality gives \(|z-w|_{2\pi}\le a\) whenever \(|z|_{2\pi}\le u\) and \(|w|_{2\pi}\le b\).
Thus the convolution equals \(\pi/a\) there, including the endpoints, giving the factor \(1+\epsilon\) in the upper bound even for atomic differences.
If \(u+b>\pi\), total probability gives \(\pi/u<1+\epsilon\), with exact normalized count one at \(u=\pi\).
Taking the sequence limit first and then letting \(\epsilon\downarrow0\) proves (2) for the original or renormalized law.

### Source coverage and scope

The first 278 lines of v268, 259 lines of v272 and 374 lines of v273 match the SHA-256 values recorded respectively in R2092, R2098 and R2099.
Their independent findings cover the inputs specified below.
R515 is a self-review, and I checked the relevant power-basis argument directly.
I found the recorded sources sufficient for the uses inspected.
Ked07 Theorem 4 at modulus and residue one with error exponent two gives the prime asymptotics after removing \(O(\sqrt y\log^2(2y))\) for higher powers from the von Mangoldt sum.
I relied on the recorded statement and earlier page inspection, with no effective threshold or new audit of the original proofs.
The selected v272 decision supplies the Kronecker attribution noted in R2098.
Den09 supplies the root formula only and ABR01 identifies the disk kernel and its normalization.

This is an independent key-step review of v282 only.
The single-angle assertion averages over centers, and the uniform assertion concerns differences for the weighted union with replacement.
Neither gives a separate estimate for each prime or establishes the existence or impossibility of the assumed sequence.
I make no adoption decision and give no full-chain completion review of either alternative for all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total logarithmic gap or arbitrarily small positive values and the separate review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed individual Task. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, multiplicities, unrestricted domain and both alternatives for scope comparison. |
| [Finding](#finding) | [Opening and question](../../claims/Yin_C_G0147_v282.md#origin) | Opening claims and mathematical relation to the earlier arc and radial bounds only. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0147_v282.md#statement) | All hypotheses, exponents, weights and normalizations, (1) and (2), replacement, arbitrary vanishing deletions and omission of the base. |
| [Finding](#finding) | [Cylinder test](../../claims/Yin_C_G0147_v282.md#test) | Full energy and moments in (3), positive probabilities, Fourier signs, regularity, repeated nodes and constant in (4). |
| [Finding](#finding) | [Heavy intervals](../../claims/Yin_C_G0147_v282.md#proof) | Partition, maximum, support, gradient cost (5), two plateau fractions, lower bound and uniform quadratic estimate. |
| [Finding](#finding) | [Mean square](../../claims/Yin_C_G0147_v282.md#square) | Arc geometry, both contributions to (1), deletion and normalization for every fixed positive lower scale factor. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0147_v282.md#pairs) | Shift, product measure, convolution bounds for closed arcs, radii near the whole circle and order of limits in (2). |
| [Finding](#finding) | [Closing limitations](../../claims/Yin_C_G0147_v282.md) | Lines 216–221 of the hashed file cover center averaging, prime weights and limits of the result, with `#scope` ambiguous between the explicit anchor and the immediately following heading. |
| [Finding](#finding) | [v273 hypotheses](../../claims/Yin_C_G0147_v273.md#statement) | Condition (1), unit and degree assumptions, depths and positive prime weights. |
| [Finding](#finding) | [v273 Theorem 2](../../claims/Yin_C_G0147_v273.md#arcs) | Actual angles, radius scale, mass and uniformity in (8) for the full union. |
| [Finding](#finding) | [v273 parameters](../../claims/Yin_C_G0147_v273.md#proof) | Scale and sums in (9) needed for (13) only. |
| [Finding](#finding) | [v273 radial estimates](../../claims/Yin_C_G0147_v273.md#radial) | All normalizations of (13), both sign tails, linear interpolation and (14). |
| [Finding](#finding) | [v273 frequency calculation](../../claims/Yin_C_G0147_v273.md#kernel) | Integration by parts, norm of the exponential sum and interpolation costs in (15). |
| [Finding](#finding) | [v273 smoothing](../../claims/Yin_C_G0147_v273.md#smoothing) | Multiplier, (16) and (17), and the integrated kernel tail for radii in \((0,\pi]\). |
| [Finding](#finding) | [v273 summation](../../claims/Yin_C_G0147_v273.md#tails) | Central term, zero and nonzero tails and the integrated estimate yielding (8). |
| [Finding](#finding) | [v273 selection](../../claims/Yin_C_G0147_v273.md#decision-power-projections-and-local-counts) | Selected local count argument, full radial input and independent review. |
| [Finding](#finding) | [v272 hypotheses](../../claims/Yin_C_G0147_v272.md#statement) | Absolute logarithmic sums, positivity, full degree and same-sign minima. |
| [Finding](#finding) | [v272 full energy](../../claims/Yin_C_G0147_v272.md#energy) | Ordered sums (3), inequality (4) and (5)–(6) at unit dilation only. |
| [Finding](#finding) | [v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | Nonnegative frequency kernels, arithmetic remainders and diagonal and mixed costs in (4). |
| [Finding](#finding) | [v272 prime sums](../../claims/Yin_C_G0147_v272.md#optimization) | Depth range and constants in (9) at unit dilation. |
| [Finding](#finding) | [v272 equality](../../claims/Yin_C_G0147_v272.md#equality) | Conditional scaling and nonnegative remainders giving (6). |
| [Finding](#finding) | [v272 selection](../../claims/Yin_C_G0147_v272.md#decision-two-logarithmic-radii) | Adopted full radial estimate, independent review and subsequent source identification. |
| [Finding](#finding) | [v268 weights](../../claims/Yin_C_G0147_v268.md#statement) | Unit hypothesis, cutoff and total measure conventions. |
| [Finding](#finding) | [v268 prime sums](../../claims/Yin_C_G0147_v268.md#primes) | Prime integrals, masses, moments and cost constants, including the vanishing base proportion. |
| [Finding](#finding) | [v268 selection](../../claims/Yin_C_G0147_v268.md#decision-weighted-primes-with-traces) | Selected prime estimates and their review only. |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part A on full powered lists and discriminants at preserved degree. |
| [Finding](#finding) | [C231 power basis](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Embedding fibers and determinant in (1)–(3) as used in v272. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the power-basis argument and self-review at that scope only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm from the root product, including unit-circle roots, without using the height assertion. |
| [Finding](#finding) | [Disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded inspection of printed pages 12–15 for the disk formula, positivity and probability normalization only. |
| [Finding](#finding) | [Prime estimates](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, page 3, at modulus one at statement depth only. |
| [Finding](#finding) | [Prime source edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture and page identification. |
| [Finding](#finding) | [Kronecker identification](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed page 322, irreducible unit case and coefficient bound, with positivity proved locally in v272. |
| [Finding](#finding) | [Powered multiplicities](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Section 4.2, page 326, full-degree qualification of prime divisibility. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9, polynomial discriminant convention only. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2, absolute monic product convention only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 covering embedding multiplicities and the power-basis determinant. |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Independent v268 coverage of the prime weights and recorded page check of Ked07 Theorem 4. |
| [Finding](#finding) | [R2098](Yin_R_G2098_v1.md#finding) | Independent v272 coverage of the full kernel, arithmetic costs, equality estimates and source qualification. |
| [Finding](#finding) | [R2099](Yin_R_G2099_v1.md#finding) | Independent v273 coverage of its radial input, one-frequency argument, smoothing and actual arc counts. |
