---
author: Yin
---

# Isometries with small mean weight error on the unit circle

<a id="finding"></a>
## Independent finding on C957 v7

At 2026-12-28T07:34 UTC I found the full [classification](../../claims/Yin_C_G0957_v7.md#statement), proof and consequences valid.
I reviewed for Yin in a separate context and took no part in developing the argument.
The input from the origin through the conclusion before assessment had SHA-256 `619B9D30C9599509BA56BF5B9D19AF355C98253CC7340BF1866A1B5AAC25E09F`.
I received no prior verdict on v7, development discussion or author defense.
While reading the end of the equal weight comparison, I also saw the start of the assessment of v6.
I reported my initial findings on v7 before consulting review records, the other assessments or the cited strategy and Task passages.

### Uniformity and the two lines

Fix \(C\ge1\).
If no common threshold existed, one could take the two strict upper bounds on \(\mu,\delta\) to be \(1/h\) for successive integers \(h\) and select exceptions after rescaling.
The coefficient bounds \(\binom{2n}{k}e^\mu\) give finiteness at bounded degree, hence \(n\to\infty\).
All fixed degree thresholds apply eventually with measure ceiling one.
A real trace at each embedding forces every nonreal root onto the circle.
Positive measure gives a real pair, and the real count \(r=O(\sqrt{n\log n})\) leaves neutral pairs.

The real embedding space complexifies to the full coordinate space by invertibility of the power evaluation matrix.
Polarization gives the Hermitian isometry there.
For an \(F\)-linear map \(M_u+M_vJ\), the two columns at one neutral pair give \(\overline{u_x}v_x=0\).
A real embedding forces an isometric multiplier to be a sign.
In the inversion case the neutral pair gives \(vJ(v)=1\) by injectivity, and the integral image of one makes \(v\) a unit.
Comparing coordinate norms yields the stated weight identity.

Otherwise \(A\) and \(UAU^{-1}\) are normal in the same metric.
The two multipliers in the classification of C926 v47 have equal absolute values at a real embedding by (12), since the source and target weights coincide.
Their quotient is a sign, and the same equation equates the weights after multiplication by \(s\) within each pair.
Thus \(t=s/J(s)\) gives \(w_x|t_x|^2=w_{x^{-1}}\), including at real roots.
The bounds on \(t_x\) follow by taking square roots of weight ratios.
After the sign choice, \(U\) preserves the plus line of \(M_tJ\) and fixes the minus line pointwise.
Projection to the latter gives (2).
For \(yJ(y)=1\) the resulting factorization is \((y-\alpha^j)(y+t\alpha^{-j})=0\).
The second choice at an even nonnegative exponent makes \(t=-y\alpha^j\) integral, with integral inverse \(J(t)\).

### Sampling and the real embeddings

At depth \(1/n\) on the original list, the energy lower bound and integral discriminant upper bound give \(\mu\gg(\log n)^{-3}\).
Hence \(L\ge\mu/r\gg n^{-1/2}(\log n)^{-7/2}\).
Here \(r=o(\eta n)\) and \(\delta\le\eta^2\), including \(\delta=0\).
Minimality gives \(D(b)\le e^{2L}\eta n\), while \(e^{2bL}\le D(b)\le r e^{2bL}\).
Consequently \(bL\to\infty\), \(b\ll\sqrt n(\log n)^{9/2}\), and \(1\le pL<1+L\) gives \(a/b\to1\).
For \(j\ge a+2\), \(D(j-1)\ge e^{-8pL}D(b)\).

For \(j>b\), \(m\ge2p\) and \(j-2m\in\{a,a+1\}\).
All coefficients are real and \(Q(0)=1\), so the correction uses only permitted earlier powers.
The partial sum kernel has the same \(O(\log n)\) integral bound up to \(5n\).
The derivative estimate for \(B-1\) away from one and the cancellation of its constant value in the convolution are uniform in the truncation.
The count in C957 v6 (2) bounds the normalized squared envelope on \(d_x\le\epsilon\) by \(O(\epsilon(1+\log(1/\epsilon))^2+n^{-1/4}(1+\log n)^2)\).
First let \(n\to\infty\) for fixed \(\epsilon\), then let \(\epsilon\downarrow0\).
Convexity transfers the resulting uniform mean square bound to \(Q\).

For the tail at coefficient \(m_0+1+k\) exactly \(\min(p,k+1)\) truncations omit the coefficient.
At coefficient \(m-k\ge0\) the same number retain it.
After division or reversal, both evaluations at \(\rho_i\) therefore use the same geometric weights and opposite Fourier directions.
The second sum may be extended by zero coefficients.
The absolute circle mean of the kernel is bounded by \(2/[p(1-\rho_i^2)]\) by integrating the squared geometric series.
For \(\lambda_i\ge L/4\) this is bounded uniformly because \(1-\rho_i^2\gg L\).
The exterior exponent is \(j-2m_0-2=j-2m+2p-4\le b\), and the interior exponent is \(2m-j\le0\).
Thus the large depths cost \(O(D(b)+r)\) in squared norm.
At smaller depths the maximum principle gives a total cost \(O(r e^{bL/2}\log^2(2n))=o(n)\).
For \(j\le b\) the uncorrected real cost is at most \(D(b)+r\).

### The norm tests and propagation

On the allowed earlier span, \(W\) carries the correction to a vector with neutral norm \(o(\sqrt n)\).
For \(j\le b\) the correction vanishes.
The triangle inequality on neutral coordinates and \(\|Uq_j\|_w^2=2(n-r)+o(n)\) give the asserted upper bound for \(y\).
At a real coordinate both \(Uq_j\) and \(Wq_j\) are \(O_C(\sqrt n)\), while \(W\alpha^j\) is \(O_C(e^{j\lambda_i})\).
The positive logarithm cost \(O_C(r\log n+j\mu)\) is \(o(n)\) uniformly up to \(5n\).

Each neutral pair contributes \(|y_x|^2\) once to the absolute norm from \(K\).
The logarithmic weight error is \(O_C(n\delta)\).
Since \(y\) is nonzero and integral, the sum of \(z_i-1-\log z_i\) is nonnegative and \(o(n)\).
It dominates the sum of \((\sqrt{z_i}-1)^2\), so Cauchy–Schwarz gives \(\sum_i|z_i-1|=o(n)\).
Removing the weights costs \(O_C(n\delta)\) in addition to a bounded factor.
At each real pair the modulus of \(yJ(y)-1\) is at most twice the product of the two moduli truncated below at one.
Its absolute norm from \(F\) is therefore at most \(e^{o(n)}o(1)^{n-r}<1\), forcing vanishing.

In (6) the inverse branch supplies a unit, and swapping the powers preserves the real inner product.
The left real contribution is at least \(D(j-1)/C\) even at negative roots.
The right real terms involve only exponents \(\pm2\), so cost \(O_C(r)\).
The two neutral weight errors and the left frequency-two sum are \(o(\eta n)\).
For \(j>8b\) the lower bound \((\eta n/r)^4\gg n^2/(\log n)^6\) exceeds even the trivial neutral bound.

Otherwise the unweighted neutral product on the right, apart from sign, is \(x^{2j-2}/t_x\).
At the exterior embedding of depth \(L\) its defining unit \(\gamma\) has modulus at least \(e^{(2j-2)L}/C\to\infty\).
Thus \(J(\gamma)=\gamma^{-1}\) excludes membership in \(F\).
Full degrees of powers exclude torsion quotients of distinct conjugates of \(\alpha\).
The real count is smaller than the block size, so some block contains a mixed triple.
Conjugating complex conjugation by a lift of the three-cycle on that triple and multiplying by complex conjugation gives a double flip.
Independent alternating actions and transitivity on blocks give every within-block double flip.
Any nonsingleton root block through \(\alpha\) must contain \(\alpha^{-1}\), since a double flip can invert \(\alpha\) while fixing a second root on any different label.
Hence every proper subfield lies in \(F\), proving \(\deg\gamma=2n\) directly.

Its measure is at most \((2j-2)\mu+2r\log C\).
For this new list the ordered discriminant estimate at \(1/n\) bounds the squared first reflected moment by \(O(n(\log n+m(\gamma)))\).
Separability and monic integrality suffice for this upper estimate, with no bound assumed on the degrees of powers of \(\gamma\).
Deleting at most \(2r\) reflected or interior terms costs at most \(2r\).
The remaining bound \(O_C(n^{3/4}(\log n)^{9/4})=o(\eta n)\) contradicts (6).

The initial interval has \(4p\) steps in the integer index and contains consecutive even exponents for either parity of \(a\).
Agreement and the uniform norm test propagate through the largest even exponent at most \(5n\).
Since \(a=o(n)\), this supplies a multiple of a full power basis of \(\alpha^2\), contradicting failure of \(F\)-linearity.
Conversely all listed maps preserve the metric and send the indicated order into the algebraic integers.
The sign choices preserve the measure, and \(M_tJA\) squares to the identity.
If \(U\) preserves the original order, an order unit \(u\) gives the isometry \(M_u^{-1}UM_u\) for the modified weights, preserving that order and conjugating the product with \(A\).
No assertion of existence of such a weight adjustment is needed.

### Inputs, sources and limits

I found no missing source or unresolved dependency for these uses.
The equal weight comparison needs only the first \(n\) even powers because the remaining action after fixing the antisymmetric summand is determined by a basis of \(F\).
I checked the cited steps against [R2450](Yin_R_G2450_v1.md#finding), [R2444](Yin_R_G2444_v1.md#finding) and [R2445](Yin_R_G2445_v1.md#finding).
Neither a degree record nor invariance of a lattice is needed for the two-column calculation or the normalization.
For the latter I checked the descent and paired weights of [C926 v47](../../claims/Yin_C_G0926_v47.md#descent) with [R1854](Yin_R_G1854_v1.md#finding), using the fixed label portion of [R1852](Yin_R_G1852_v1.md#finding).
For the energy lower bound only the original full degree orbit enters the prime average in [C926 v18](../../claims/Yin_C_G0926_v18.md#primes), as checked in [R1642](Yin_R_G1642_v1.md#finding).

I used the first conclusion of C345 v270 with its [independent review](Yin_R_G0562_v270.md#finding).
The [primitive alternatives](Yin_R_G0562_v268.md#finding) and [classical exclusion](Yin_R_G0562_v269.md#finding) use the same [three subspace cases](../literature/LS99/Yin_U001.md#subspace-action).
For the block bound the [rank-two height product](../literature/AD99/Yin_U001.md#ad99-u001) applies to different labels with joint degree at most twice the degree times the block size and logarithmic exponent \(212\).
I compared the [earlier field lattice review](Yin_R_G0562_v277.md#finding) with the direct block argument above.
I relied on the reviewed primitive group results and recorded source inspections without a new audit of their underlying proofs.
The strategy and Task references identify the original order test and the total logarithmic measure convention.
This review covers the intermediate result only and gives no conclusion on arbitrary normal metrics, integrality of a characteristic polynomial alone or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0957_v7.md#origin) | Original order test and distinction from the fixed antisymmetric summand. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0957_v7.md#statement) | All quantifiers, common scaling, shared threshold, integrality, both directions of (1) and measure. |
| [Finding](#finding) | [Pair](../../claims/Yin_C_G0957_v7.md#pair) | Both linearity cases, scaled weights, the sign, (2), (3) and unit inference. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0957_v7.md#scale) | First crossing, rounding, \(a/b\), uniform lower bound (4) and \(\delta=0\). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0957_v7.md#approximation) | Span, sampling, averaged tail and reversal, both depth ranges and uniform (5). |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0957_v7.md#norm) | Restriction of the correction, real costs and both integral norm arguments. |
| [Finding](#finding) | [Agreement](../../claims/Yin_C_G0957_v7.md#agreement) | Both orders of the choices, (6), both ranges, field degree and reflected first moment. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0957_v7.md#conclusion) | Initial interval, induction, shifted basis, converse, product measure and conjugation by an order unit. |
| [Finding](#finding) | [S39](../../strategies/Yin_S_G0039.md#remaining) | Original order question for totally real trace, for context only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the continuation cited in the origin only. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure convention and distinction from the unrestricted gap. |
| [Finding](#finding) | [C957 v1](../../claims/Yin_C_G0957_v1.md#real) | Sign and equality of paired weights for a rational isometry. |
| [Finding](#finding) | [C957 v2](../../claims/Yin_C_G0957_v2.md#square) | Orthogonality of two columns independent of lattice conditions. |
| [Finding](#finding) | [C957 v6 statement](../../claims/Yin_C_G0957_v6.md#statement) | Equal weights and the first \(n\) even powers. |
| [Finding](#finding) | [C957 v6 reduction](../../claims/Yin_C_G0957_v6.md#reduction) | Fixed antisymmetric space after a sign in the comparison. |
| [Finding](#finding) | [C957 v6 angles](../../claims/Yin_C_G0957_v6.md#angles) | Real count, scale of \(L\), frequency two and truncated logarithms in (1)–(3). |
| [Finding](#finding) | [C957 v6 window](../../claims/Yin_C_G0957_v6.md#window) | First crossing calculation with the changed level and interval. |
| [Finding](#finding) | [C957 v6 polynomial](../../claims/Yin_C_G0957_v6.md#polynomial) | Partial sum kernel, cancellation and extension of the uniform estimate to \(5n\). |
| [Finding](#finding) | [C957 v6 integer](../../claims/Yin_C_G0957_v6.md#integer) | Convexity, two norms and the changes required by the weights. |
| [Finding](#finding) | [C957 v6 induction](../../claims/Yin_C_G0957_v6.md#induction) | Trace basis and smaller integrality assumption for comparison. |
| [Finding](#finding) | [C926 v45](../../claims/Yin_C_G0926_v45.md#fixed-labels) | Real root count and within-block double flips from the mixed triple. |
| [Finding](#finding) | [C345 v277](../../claims/Yin_C_G0345_v277.md#statement) | Proper subfields in the independent inversion case. |
| [Finding](#finding) | [Root blocks](../../claims/Yin_C_G0345_v277.md#lattice) | Double flip fixing the second root and the subgroup correspondence. |
| [Finding](#finding) | [C926 v18](../../claims/Yin_C_G0926_v18.md#distances) | Ordered discriminant estimate (4) for a single separable monic integer polynomial at \(1/n\). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0926_v18.md#energy) | Lower bound (1) for the original orbit at exponent one. |
| [Finding](#finding) | [C926 v47](../../claims/Yin_C_G0926_v47.md#statement) | Necessity under common normality at bounded measure. |
| [Finding](#finding) | [Scaled metrics](../../claims/Yin_C_G0926_v47.md#weights) | Equality (12) in the same source and target metric. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | First conclusion on independent alternating actions at the original degree. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Block size, separate factors and lift of a supported three-cycle. |
| [Finding](#finding) | [Subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | Agreement of the three cases between the two reviewed primitive group inputs. |
| [Finding](#finding) | [Height product](../literature/AD99/Yin_U001.md#ad99-u001) | Recorded Theorem 1.6 at rank two for the size bound on a block. |
