---
author: Yin
---

# Independent review of reciprocal lifts under finite free addition

<a id="finding"></a>
## Contraction and the necessary conditions on an integral factor

At 2026-12-28T04:45 UTC I independently reviewed [C949 v1](../../claims/Yin_C_G0949_v1.md#test) as an isolated Codex agent for Sheng Yin.
The file through [the final limitations](../../claims/Yin_C_G0949_v1.md#limits) had SHA-256 `FBA6A67C3698ADA534BA79DECE2923C1ADBBF79C16A7A2E4E399760B6469E170` and no assessment.
I took no part in developing the argument and reported my initial findings from the candidate before reading the cited materials and their applicable reviews.
I found no mathematical gap in (1), (1a), (2), (3), the whole-polynomial obstruction or the conditional descent.
The attribution for the polarization step is supplied below.
I checked the mathematical scope of the opening description without investigating draft history, private discussions or strategy choices.
This review concerns an intermediate result and leaves the existence of the desired integral factor open.

### Normalization and motion of the roots

Each trace \(x=z+z^{-1}\) contributes the quadratic \(Z^2-xZ+1\), including a double root at an endpoint.
The sum of the two focal distances is \((|z-1|^2+|z+1|^2)/|z|\), so its radial cost is exactly the logarithm of the larger root modulus.
The coefficient multiplying the two elementary symmetric functions of indices \(i,j\) in the permutation average is the avoidance probability \(\binom{g-i}{j}/\binom gj\), with the common sign \((-1)^{i+j}\).
This agrees with the unscaled monomial coefficient convention in MSS15.
The quadratic additive example has constant term \(1/2\), whereas multiplying the weight by \(\binom gi\binom gj\) gives \(\binom g{i+j}\binom{i+j}i\) in the binomial class.
Those are tests of the whole output.
The sum over coefficient pairs and the unchanged degree explain the scope of the comparisons with C872 and C904.

Substituting one slot in the symmetric multiaffine polynomial gives the stated derivative correction since all \(n\) free partial derivatives agree on the diagonal.
For \(k>0\) the reciprocal sum has strictly negative imaginary part, and Cauchy–Schwarz bounds the imaginary part of its reciprocal times \(n\) below by \(n\Im V/k\).
This excludes a zero after substitution, including when the current degree is less than the number of slots.
The constant case preserves nonvanishing.
The same property for \(w_i=T-u_i-s\) excludes a zero when \(\Im T>0\) and \(\Im s\le0\).
Thus the real rational function \(A_1/A_0\) has nonpositive imaginary part in the upper half-plane, including at a zero of its numerator.
A higher pole or negative residue would violate that sign on an upper semicircle at a pole.
The expansion \(1/T+O(T^{-2})\) fixes the sum of the residues and excludes a polynomial part.
The quotient decreases from positive to negative infinity in each gap and from positive infinity to zero after the last pole.
For a positive change there is one new root in each such interval, and inserting the unchanged common roots preserves the weak interlacing.
Symmetry of the lists and translation now give the required Lipschitz bound even at multiple roots.

### Analytic estimates

The fixed-degree homogenization in C904 applies because the coefficients of \(G\) are polynomial and its degree in \(Z\) is at most \(2g\).
The product of normalized linear factors is nonzero throughout a compact parameter space, and the multiplicative measure of each factor is its larger absolute coefficient, also for a missing leading power.
The decreasing regularized circle integrals give subharmonicity for each holomorphic parameter used here.
On the distinguished boundary all roots of the convolution stay in \([-2,2]\) by the real-root and extremal bounds.
At a zero coordinate, averaging the removed column gives diagonal \(f'/g\), which determines the remaining symmetric multiaffine polynomial coefficient by coefficient.
The extra factor is exactly \(-aZ\), also for \(g=1\).
Rolle's theorem keeps the reduced kernel in the interval, so this specialization rules out equality at an interior coordinate by the strong maximum principle.
Dividing out \(\prod_i z_i\) restores precisely the cost \(\mu\).

On a closed interpolation strip the real parts of the arguments of the hyperbolic cosines remain bounded and every imaginary shift is absorbed by the independent phases.
The monic lifts consequently have bounded continuous logarithmic measure, the phase maximum exists, and \(1-\Re(w^2)\) is nonnegative on the strip and grows quadratically at either end.
The rectangular comparison therefore proves convexity before reduction to the vertices of each cost simplex.
For a single real trace beyond two, interlacing leaves at most one exterior trace and bounds its excess by \(a(x-2)\).
Negation gives the other endpoint.
On either large semicircle one square-root real part is at least \(\sqrt{(|x|-4)/2}\), while the affine coefficients give only logarithmic growth of the measure.
This justifies comparison on both half-planes for every fixed \(a>0\).
At cost \(\mu\) the two half-angle factors have sum at most \(\sqrt2\) after removing \(2\sinh(\mu/2)\).

For the disk estimate, the derivative in \(u\) is \(\sinh(r/2)/\sqrt{u(1+u\sinh^2(r/2))}\), minimized at one.
The diameter loss follows since \(\tanh r\le2\tanh(r/2)\), and \(\log a\le-\delta\) covers the origin.
The pole of the comparison function is at \(-\mathrm i\), outside the closed upper half-disk.
On its diameter the value is \((1-|w|^2)/(1+|w|^2)\), and in that half-disk it is at least \((1-|w|)/(1+|w|)\).
Conjugating the comparison gives the lower half without any condition on the sign of the selected phase.
At each vertex of the joint simplex the other list consists of real interval traces.
The losses therefore have weights \(\mu/s\) and \(\nu/s\), with the coefficients interchanged for the second list.
This proves (1a) also when one weight is zero.

### Angular and endpoint estimates

In C147 v45 the reflected list is the complex conjugate of the list used here.
In its ordered-pair expansion each radial denominator occurs \(2(D-1)\) times, and the product of off-diagonal distances is the absolute discriminant.
With \(r=e^{-2/D}\), the diagonal cost is \(O(D\log(2D))\), the damping cost is \(D-1\), and \(r^k\ge e^{-2}\) through \(D\).
The nonzero integer discriminant and bounded measure suffice.
The radial errors cost at most \(2k\) for the phase sum and \(O_k(1)\) for actual powers since \(\sum |t_j|\le2\).
The finitely many degrees \(D<k\) for fixed \(k\) are covered by the same bounded radii.
Inverse pairing gives (4), and the monic positive-degree \(T_k\) together with constants span every fixed polynomial space.
The bounded total change to the phase traces gives the same limiting moments on the compact real projection.

For an empty arc the triangular test has Fourier coefficients \((1-\cos(ku))/(\pi u k^2)\) for \(k\ne0\) before translation.
The weighted square sum is bounded by splitting at \(1/u\), and the phase replacement through \(D\) costs at most a constant times \(\sum_{k\le D}1/(uk)\).
The tail is \(O(1/u)\) after summing over the \(D\) phases.
The resulting quadratic inequality gives \(u=O(\sqrt{\log(2D)/D})\), excluding the cutoff one for large \(D\).
At either endpoint the correct signed cosine is then positive and multiplication by \(\cosh t\) can only improve the lower bound.

For (6) the leading term in \(w\) is nonzero and the slope \(t\) exceeds every unperturbed root.
The bounded perturbation leaves opposite signs for line minus ordered root at the two ends of the real axis.
At a shared crossing the Lipschitz estimate forces vanishing order at least the number of meeting branches, so the real crossings exhaust the degree.
At \(-\mathrm i\) the arguments factor by \(-\mathrm i\) with the required signs of \(V\) and \(\eta\).
For the binary lists the weights are \(\binom rk\binom{g-r}{l-k}/\binom gl\).
Differentiation gives the displayed recurrence, where \(j\ge1\) gives \(|A_{j-1}/A_j|\le8j/g\le2\).
The lower coefficient estimate is then \(g(1/4-1/32-2/32)>g/8\), and the preceding term is absent at \(j=0\).
This includes \(l=0\) by the constant polynomial and excludes the full claimed interval next to two.
Both signs have limiting exceptional proportion below \(1/4\), so the sign can be chosen from the shifts alone.
The two lists can be increased as indicated because \(m_0\le a/4\) and \(m_0\le2\delta\), and the translated binary bound subtracts exactly \(c_0m_0\).

### Arithmetic consequences and uniformity

The monic complementary lift has nonnegative logarithmic measure even over \(\mathbb C\).
The integral competitor has degree \(2h\le2g\), so the same-degree clause of strict minimality is essential.
The bounded-degree coefficient bound ensures finiteness at bounded measure.
For shrinking records a proper factor of positive measure would contradict minimality in smaller degree, and Smyth's strict threshold gives reciprocity.
Inversion has no fixed point and the symmetric Laurent expansion in the integral \(T_j\) gives an integral monic trace polynomial.

For the irreducible exterior factor, a torsion lift would put every conjugate trace in the interval, and the endpoints are excluded for the same reason.
Distinct trace roots thus give a squarefree lift, and bounded-degree finiteness forces \(h\to\infty\).
Its individual lift roots have degree \(h\le d\le2h\), independent of whether the lift is irreducible.
Voutier bounds the total logarithmic measure of a minimal factor from below by \(\tfrac14(\log\log d/\log d)^3\).
Together with (1) this gives \((\log(2h))^{-3}\ll\sqrt a\,\mu\) eventually.
If \(a\le1/2\) on a subsequence, absorption in (8) gives \(a\ll\log(2h)/h\), contradicting that bound.
For the remaining range \(\log(2h)/(h\mu^2)\ll(\log(2h))^7/h\to0\), proving (2).

Newton's identities give degree at most \(n\) in \(s\) even for power sums past the trace degree.
Fixed interpolation nodes and the uniform root bound control the second derivative independently of the shifts or any later root collision.
At zero the simple-root velocity is \(\bar c-x_i\).
In the cosine expansion of \(T_{2k}'\) the first frequency alone contributes to the mean after multiplication by \(2\cos\theta\), giving \(4k\).
Thus the relative error in (9) is \(O_k(\sqrt{\log(2g)/g}+\delta)\), including arbitrarily small positive \(g\delta\).
Under the growth hypothesis in (3) the moment bounds for \(K,Q\) are both \(o(g\delta)\) for each fixed \(k\) because \(h\le g\).
Each discarded term has modulus at most \(2\cosh(2k\mu)\), so taking the lower limit first gives a bound \(2k\) for every fixed \(k\).

For bounded \(g\delta\) the absolute error tends to zero at both fixed indices \(2,2p\).
When the whole polynomial is integral the two differences are integers, and the first coefficient after powering is the negative full power sum.
Frobenius modulo \(p\) acts on the symmetric coefficient polynomials with all multiplicities retained, giving the required congruence without separability.
The chosen prime forces \(\Delta_2=0\), contradicting its strict sign from the relative error.
At a proper factor there is no corresponding integrality hypothesis on the complementary sums.
The divergent ratio in (3) is consistent with \(h/g\) tending to any fixed number strictly between zero and one as \(\delta\to0\).

The binomial example has constant coefficient \(-2\).
For the original reciprocal controls in C948 v6, translation by one gives Eisenstein at two and the extremal root bound gives \(v\le\log(4)/(g-1)\).
In C147 v179 the damped sum in (3), including its prefactor \(2/g\), is \(O(g^{-3/2}\sum_{l\ge1}l^{-3/2})\) by the second derivative estimate near the two critical points and integration by parts elsewhere.
Thus \(m(P)\to\log2\), so the fixed moments and the whole-output contradiction apply while vanishing measure and strict minimality are unavailable.
An individual Salem input supplies no sequence of factors.

### Source scope

I checked the cited project arguments at the interfaces below and compared them with the relevant existing findings after forming my own initial conclusions.
I checked the primary pages for the Haar probability convention in Den09, p. 1, the symmetric addition formula in MSS15, p. 2, Smyth's criterion on printed p. 169 and Voutier's normalization and theorem in arXiv:1211.3110v1, pp. 1 and 3.
I accept the last two theorems at their stated hypotheses without rechecking their full proofs.
The height used here satisfies \(d h(\alpha)=\log M(\alpha)\), so the normalized-height wording on p. 1 of Den09 plays no role.

The opening nonvanishing assertion of [the real-root argument](../../claims/Yin_C_G0949_v1.md#real) is also a special case of the Grace–Walsh–Szegő theorem.
I checked [BBL09, arXiv:0707.2340v2](../literature/BBL09/readme.md#edition), Definition 2.9 on p. 9 and Theorem 4.6 and Corollary 4.7 on p. 23.
The symmetric multiaffine average is the polarization of a polynomial with real zeros, and the open upper half-plane is convex.
I also checked [MSS15, arXiv:1504.00350v2](../literature/MSS15/readme.md#yin-arxiv-v2), Theorem 1.3 on p. 3 for real-rootedness and the upper bound on the largest root.
These locators identify known results proved locally in C949 and supply the attribution absent from that section.
I did not review the outside proofs of these two facts, unrelated parts of the comparison results or any Task completion argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0949_v1.md#origin) | Mathematical question, allowance for one factor and scope of the conclusions. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0949_v1.md#test) | Definitions, all hypotheses and quantifiers, (1), (1a), (2), (3), strict records and the whole-output assertion. |
| [Finding](#finding) | [Root motion](../../claims/Yin_C_G0949_v1.md#real) | Polarization, interlacing, common roots and Lipschitz dependence. |
| [Finding](#finding) | [Strict contraction](../../claims/Yin_C_G0949_v1.md#strict) | Degree loss, boundary values, deletion and strictness. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0949_v1.md#scale) | Strip estimates, simplex vertices and the two half-planes. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0949_v1.md#loss) | Diameter derivative, harmonic comparison, both lists and zero weights. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0949_v1.md#angles) | Discriminant estimate, fixed moments, weak convergence and both endpoint tests. |
| [Finding](#finding) | [Missing endpoint](../../claims/Yin_C_G0949_v1.md#edge) | Multiplicities in (6), binary counts and recurrence, sign choice and (7). |
| [Finding](#finding) | [Integral factor](../../claims/Yin_C_G0949_v1.md#factor) | Torsion, squarefreeness, degree, Voutier and both parameter ranges. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0949_v1.md#moments) | Polynomial interpolation, first variation, errors in (9) and the order of limits in (3). |
| [Finding](#finding) | [Whole output](../../claims/Yin_C_G0949_v1.md#whole) | Fixed prime, repeated roots, absolute and relative errors. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0949_v1.md#limits) | Comparison families, discarded roots and the remaining construction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability convention and one-variable root product. |
| [Finding](#finding) | [C948 v6](../../claims/Yin_C_G0948_v6.md#traces) | Focal distances and radial cost per inverse pair. |
| [Finding](#finding) | [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions) | Symmetric additive coefficient convention at dimension \(g\). |
| [Finding](#finding) | [MSS15 example](../literature/MSS15/Yin_U001.md#degree-two-integer-counterexamples) | The quadratic additive counterexample. |
| [Finding](#finding) | [MSS15 edition](../literature/MSS15/readme.md#yin-arxiv-v2) | Theorem 1.3 on p. 3 for attribution only. |
| [Finding](#finding) | [BBL09 edition](../literature/BBL09/readme.md#edition) | Definition 2.9 and Theorem 4.6 with Corollary 4.7 for polarization attribution. |
| [Finding](#finding) | [L460](../../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) | Additive binomial class and its whole-output scope. |
| [Finding](#finding) | [C872](../../claims/Yin_C_G0872_v1.md#statement) | Comparison with diagonal operations only. |
| [Finding](#finding) | [C904 v28 statement](../../claims/Yin_C_G0904_v28.md#statement) | Degree reduction and monic integral divisor comparison. |
| [Finding](#finding) | [C904 v28 argument](../../claims/Yin_C_G0904_v28.md#contraction) | Continuity, subharmonicity and the maximum principle. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Degree finiteness, strict minima, the competitor class and reciprocity. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the small irreducible record. |
| [Finding](#finding) | [C345 v1010](../../claims/Yin_C_G0345_v1010.md#images) | Inverse pairing for the original record. |
| [Finding](#finding) | [C147 v45](../../claims/Yin_C_G0147_v45.md#energy) | Equation (2) at the original degree and the reflected phases. |
| [Finding](#finding) | [Voutier via JT26](../literature/JT26/Yin_U001.md#external-inputs) | Nonzero nontorsion lift root, degree times height and total logarithmic lower bound. |
| [Finding](#finding) | [C911](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) modulo \(p\) for the first coefficient at exponent two. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Symmetric coefficient polynomials under Frobenius. |
| [Finding](#finding) | [C345 v1017](../../claims/Yin_C_G0345_v1017.md#sharp) | Nonunit constant coefficient of the binomial example. |
| [Finding](#finding) | [C948 v6 controls](../../claims/Yin_C_G0948_v6.md#limits) | The original reciprocal inputs, bounded positive limiting measure and absence of strict minimality. |
| [Finding](#finding) | [C147 v179 family](../../claims/Yin_C_G0147_v179.md#family) | Irreducibility and small logarithmic radii in that comparison. |
| [Finding](#finding) | [C147 v179 measure](../../claims/Yin_C_G0147_v179.md#measure) | Damping and the uniform oscillatory estimate through (3) for the limit alone. |
