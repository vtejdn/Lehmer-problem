---
author: Yin
---

# Concentration for integral finite free products with positive rank density

## Finding

I found no unresolved mathematical gap in the full argument of C1011 v4, including (1)–(18), the rational examples and the implication for whole reciprocal lifts.
For fixed \(0<\delta\le1\), integral output and \(\delta n\le r\le s\le n\), the bound \(4+o(1)\) on the largest output root forces a positive integer of multiplicity \(n-o(n)\) in one input.
The input and integer can vary along the sequence.
Under the weaker output decomposition assumption the two nonscalar limits are exactly the alternatives in (3), with the stated restriction on rank for their realization.

I performed this initial independent review for Sheng Yin at 2026-12-31T06:07 UTC as a separate Codex reviewer with no role in developing or repairing the proof.
I checked the entire working file [Yin_C_G1011_v4](../../claims/Yin_C_G1011_v4.md#statement) with SHA-256 `A0F1E56A976FBF928906AC7ACD4880C134293FD03F7FFFA94177F9BCCD1F87E9`.
The delegation supplied the fixed object, the research scope and the main agent's startup information.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant fixed decisions, selected passages of R2963 and R2954 and the cited source evidence.
The reference to prior adoption in the candidate's introduction served only to locate the additive precedent.
I used no development dialogue, author defense, adjacent candidate or private guidance.

### Real pencil and compactness

A fixed set of \(j\) positions has uniform image, giving the single denominator in (1).
The first coefficient gives the full mean \(\bar a\bar b\), and \(e_r(a)e_r(b)>0\) gives the exact rank even when \(r<s\).
For a spectral argument \(X\) in the upper half-plane the initial diagonal has zeros \(X/b_j\) for \(b_j>0\), with nonzero constant factors for \(b_j=0\).
For any real specialization \(u\), the reversed polynomial \(v^kQ(u+1/v)\) has leading coefficient \(Q(u)\ne0\).
Its zeros away from zero are strictly below the line.
The logarithmic derivative has strictly negative imaginary part for nonzero \(v\) in the closed upper half-plane whenever such a zero occurs and equals \(k/v\) otherwise.
Differentiation therefore excludes zeros of the specialized diagonal throughout the closed lower half-plane, with \(t=u\) checked by substitution.
Iteration handles negative entries of the varying real list as well as deficient diagonal degree.
Real coefficients then give real roots, and the common strict sign at negative \(X\) for nonnegative lists gives positivity after removal of the exact zero factors.

For \(n>1\) the coefficient of \(-t\) in the pencil has degree \(n-1\) and leading coefficient \(\bar b>0\).
A nonreal zero of \(B_0\) would persist in a small disk disjoint from the real line by uniform convergence of \(-F_t/t\) on its boundary and strict disk comparison.
The quotient \(F_0/B_0\) omits real values above the line, and its behavior at imaginary infinity fixes the positive sign.
Consequently \(F_t/B_0\) has nonnegative derivative to the right of the last zero of \(B_0\).
If the last zero of \(B_0\) lay strictly beyond all roots of \(F_t\), the quotient would tend to positive infinity on approach from the right, contradicting monotonicity.
Hence \(B_0\) is nonnegative at the largest root of \(F_t\), including a possible common zero.
Increasing \(t\) leaves the new monic polynomial nonpositive there.
The linear case follows directly.
Zeroing all other entries yields (5), and the two positive root products are integers at least one.
Thus both means are at least \(\delta\), giving uniform compactness without an initial bound on the inputs.

### Exact masses and the arcsine component

The quantile extraction applies simultaneously to the three lists, with both rank fractions convergent after further extraction.
For an irreducible factor of degree \(l\) the ordered discriminant bound gives \(b_0/l\le1/l+\sqrt{\log C/\log(1/d)}\) in any interval of length \(d<1\).
Weighting by degree includes repeated factors.
After choosing a large degree cutoff, the finitely many smaller factors permit isolation of any fixed point from every other small-degree root.
Continuous cutoffs shrinking to that point show that its exact proportions converge to the atom mass.
Gauss's content rule and monicity give integral factors, so positive limiting mass entails algebraic integrality and equal masses at all conjugates.
Even with rational output, \(2^{-n}\le e_r(a)e_r(b)/\binom nr\le d^k C^n\) for \(k\) positive roots at most \(d\).
Letting \(d\) decrease to zero excludes extra mass there and proves (6) with the full degree normalization.

The translated output \(F(X+2)\) meets the centered radius hypothesis in C1003 v2 when \(f\) is integral.
For an input supported in the limit on \([0,4]\), continuity makes the average excess \(e\) tend to zero.
A nonlinear irreducible misses both branch values, so its monic lift has distinct roots and nonnegative log absolute discriminant.
For points on opposite sides of the circle \(|1-w_i\overline{w_j}|\) equals the original distance divided by the two exterior radius factors.
For points on the same side the difference of the squared moduli is \((1-|w_i|^2)(1-|w_j|^2)\ge0\).
Summing the smoothed logarithms over ordered pairs and dividing by \(L^2\) costs at most \(2E(W)-\tfrac12\log s_0\) off the diagonal and \(L^{-1}\log(1/(1-s_0))\) on it.
Absolute convergence for fixed \(s_0<1\) justifies the series, whose nonnegative terms bound each fixed mode.
Taking growing degrees with \(E(W)\to0\) first and then \(s_0\uparrow1\) kills every nonconstant phase mode.
For each fixed integer power, uniform bounds on the radii and reciprocals bound the mean error in replacing that power by its phase by a constant times \(E(W)\).
The doubled traces thus converge in moments and by polynomial approximation to \(\mathcal A\).
For each test function the sequential estimate is uniform on \(l>N,\ E(W)\le1/N\) as \(N\) grows.
At fixed \(N\) the discarded high-excess weight tends to zero, and exact proportions determine the weights of the finitely many low-degree factors.
This proves (7) even with a vanishing fraction of outliers.
Averaging the two absolutely convergent geometric series in (8) gives the displayed kernel, with negative sign on the negative axis.

### Negative arguments and analytic continuation

For \(t>0\) the derivative of \(D_\eta(-t)\) with respect to \(t\) is the strictly positive integral of \(x/(t+x)^2\).
The zero masses in (6) make \(1-\alpha<y<1\) the common inverse interval.
At \(u=1-y\) the Bernoulli sum for \(t_\eta=1/d_\eta(y)\) has expectation \(un+o(n)\) and variance at most \(n/4\).
The second moment therefore supplies an index with probability at least \(3/(4(n+1))\) within \(o(n)\) of \(\lfloor un\rfloor\).
The mass of \((0,\infty)\) strictly exceeding \(u\) supplies a fixed threshold exceeded by at least \((u+\epsilon)n\) entries for large \(n\).
Counting extensions of each subset gives the stated bounds on consecutive coefficients and hence uniform positive lower and finite upper bounds on intervening probability ratios for this fixed \(u\).
The log probability at the required index is \(o(n)\).
In (10) the normalized log coefficient limits are differentiable functions, with derivative \(-\log t_\eta\) by cancellation at the defining integral.
Differentiation takes place after passage to the limit.
Subtracting the rate for the constant list with parameter \(u/(1-u)\) gives \(t_\sigma=t_\lambda t_\rho(1-u)/u\), precisely (9).

For a nonscalar input strict Cauchy–Schwarz gives \(\Im(1/G_\eta(w))>\Im w\).
Thus \(h_\eta\) and \(M_\eta\) both have positive imaginary part, and \(M_\eta=w h_\eta\) forces the sum of the two factor angles below \(\pi\).
On the negative ray \(h_\eta>0\).
Projection of the resolvent kernels onto the middle of their angular interval gives the stated lower bound for \(|G_\eta|\).
This bounds \(|1/h_\eta|\) near zero in the sector, and the positive finite limit of \(h_\eta\) at infinity controls the other end.
Once \(r_-\) is chosen strictly below both image moduli, continuity away from zero supplies the common upper cutoff \(r_+\).
Every sector fixed point of the composition lies between these radii since the first image already exceeds the lower cutoff.
The first map sends the negative ray to angle \(\theta\), and the second sends that angle strictly inside.
Both maps send all other allowed angles strictly inside.

The logarithm cut along the positive ray misses the compact sector and its images.
In the resulting rectangle the homotopy to an interior constant has no boundary fixed point.
Disjoint interior disks with strict boundary comparison preserve multiplicities locally, and a positive minimum on the compact complement prevents new zeros there.
The count is one, so the fixed point is simple.
Strict angles persist locally and uniqueness patches the implicit branches.
Near infinity the inverse germs have leading terms \(z/m_1(\eta_{3-i})\) by (6).
On large negative arguments \(z=-d_\sigma(y)\) the product of the two negative inverses is \(d_\sigma(y)y/(1-y)=zM_\sigma(z)\).
The identity extends as a germ, and at large imaginary \(z\) the resulting coupled equations put both arguments in the open second quadrant.
Uniqueness there and analytic identity give (11) throughout the upper half-plane.
Both sums in (12) lie strictly between zero and \(2\pi\), removing angle ambiguity.

### Positive atoms and the upper endpoint

At a positive output atom the divergent common \(D\) bounds both arguments from above in modulus, and the product tending to \(x>0\) bounds them from below.
The angle identity gives subsequential ratios \(s_i\ge1\) with sum \(1+1/d\).
After multiplication by \(\Im\omega_i/|\omega_i|\) the resolvent integrand for \(D\) is bounded by one in modulus and tends to zero away from \(x_i\).
The scaled modulus tends to \(ds_i\), giving (13) even for tangential approach to the input atom.
Distinct output atoms require distinct pairs and any two pairs must share a coordinate by the total mass bound.
If two pairs share one coordinate, a pair avoiding it would need both of their distinct other coordinates.
Thus a common mass \(p_0<1\) forces distinct opposite masses exceeding \(1-p_0\), hence finitely many.
For \(k\ge2\) and a common first coordinate the sum is at most \(\beta-k(1-p_0)<p_0\le\alpha\).
For a single pair the output mass is less than the first input mass because the second law is nonscalar.
For a common second coordinate of mass \(q_0\) the sum is at most \(\alpha-k(1-q_0)<\alpha\).
The empty case also leaves positive mass since \(\alpha>0\).
The assumed decomposition now gives \(c>0\).

On compact subintervals above four, \(D_\sigma-1\) stays away from zero and \(zM_\sigma\) stays bounded away from zero.
Together with the expansions at infinity these facts bound each argument in modulus above and below.
The angle bounds then give \(\Im\omega_i(x+\mathrm i y)\) between positive multiples of \(y\).
The first Fourier coefficient on the circle of radius \(y/2\) has modulus \(y|\omega_i'|/4\), giving a uniform local derivative bound and continuous real limits.
Reflection and the lower angle inequality imply \(\omega_i'(x)/\omega_i(x)\ge1/x\).
Thus the real image is open and unbounded above, with compact inverse intervals for compact subintervals.
The quotient \(D_\sigma/\omega_i\) has imaginary part \(O(y)\), so Fatou bounds the inverse-square integral locally uniformly on this image.
Integrating in the real image variable excludes even singular mass in its interior.
The branches therefore lie above the input supports, and divergence of \(D_\sigma\) at four sends them to the two maxima.

The product tends to four, while multiplying the normalized product difference by \(D\) gives \(P+Q=1+\sigma(\{4\})\).
The cross term tends to zero because both relative increments are \(O(1/D)\).
Both endpoint masses are positive since neither input is scalar.
Each embedding preserves \(AB=4\) and sends each endpoint to a nonnegative conjugate at most that endpoint.
Equality in the product fixes both, giving the three integer pairs.
For maximum one or two the arcsine weight vanishes by support.
For maximum one, a nonzero atom has a positive integer norm and all its conjugates lie in \((0,1]\), forcing the atom to be one.
For maximum two, subtracting one from an atom different from one gives a nonzero algebraic integer with all conjugates in \([-1,1]\), so the absolute norm forces the atom to be zero or two.

### The lower endpoint and reciprocal scaling

With maxima two the input transforms have isolated simple poles at two.
If \(a=\sigma(\{4\})>0\), the expansion \(x-4=4a/D+O(D^{-2})\) first gives \((x-4)D\to4a\), then \(D-4a/(x-4)=O(1)\).
This contradicts the remaining divergent arcsine term, so \(P+Q=1\).
At zero the finitely many positive atoms contribute \(O(t)\) to \(D_\sigma(-t)\), giving quadratic inverse vanishing at \(y_0=1-\alpha\).
Each discrete input inverse vanishes linearly at its own lower endpoint.
For \(\alpha<\beta\) only the first vanishes at \(y_0>0\).
For \(\alpha=\beta=1\) the prefactor in (9) removes one order of vanishing.
Both cases contradict the quadratic behavior.
For the remaining equal rank fraction \(t_0<1\), the masses at one sum to \(2t_0-1<1\).
By (13) and exclusion of four the only possible positive atom is two.
The positive output part thus has mean contribution \(2t_0\), and (6) reduces to \(UV=0\).
Reciprocal scaling in this case respects every coefficient and the common transform values.
Only the resulting finite support is used for the scaled input, so no integrality hypothesis on a divided polynomial is needed.

### Rational inversion and examples

The Bernoulli argument is \(1+\gamma/(D-1)\), giving \(w=zD/(D-1+\gamma)\) and (15).
The output zero mass dominates \(1-\gamma\) in either ordering, so \(Y\) represents a positive measure of mass \(\gamma\).
In the coordinate \(J(u)\) its transform is rational and the arcsine term diverges without cancellation at both real endpoints.
Thus \(W\) has the claimed simple pole at zero and takes values four and zero at \(1,-1\).

Clearing a common denominator to power \(2N\) puts the \((N+1)^2\) monomials in a space of dimension \(O(N)\).
Nonconstancy of \(W\) rules out a relation in the first variable alone.
Its simple pole identifies the relation for \(G_\nu\) near infinity, and the identity continues throughout the upper half-plane.
At each atom division by the highest power of \(G_\nu\) forces the leading coefficient polynomial to vanish there.
This proves finiteness of the atoms before the rational part of \(G_\nu\) is used.

Since \(1/G_{\mathcal A}(J(u))=u^{-1}-u\), formula (17) recovers the small branch.
For \(c_\nu>0\) the same recovery at \(W=J(v)\) gives \(v\) rational in \(u\), with \(v(0)=0\) and \(v'(0)=\gamma\).
In reverse, \(J(v)\) and \(G_\nu(J(v))\) recover \(z,Y(z)\) by (15), then \(u\) by (17).
These inverse germs give inverse rational maps, and homogeneous substitution without a common projective zero makes their degrees multiply to one.
The unique preimages under \(J\) of four and zero force \(v\) to fix \(1,-1\).
Fixing zero as well contradicts \(\gamma<1\).
For \(c_\nu=0\) the reverse calculation works in \(w\) itself.
The resulting Möbius map \(W\) has pole zero and the two prescribed values, giving \(2+2/u\) and \(\gamma=1/2\).
Consequently \(y=u/(2(1-u^2))\) and \(G_\nu=(w-2)/(w(w-4))\).
Moment uniqueness on compact intervals and undoing the scalings give (3).

For the half-rank examples, real-rootedness and the strict common sign above four give the support bound.
Substitution of the two input inverses into (9) gives \(d_\sigma(y)=(2y-1)^2/(y(1-y))\) since \(AB=4\).
The positive square root for \(y>1/2\) determines the same law along every convergent subsequence independently of the decomposition hypothesis.
These examples meet the rank bound exactly for the stated range of \(\delta\).

### Prime obstruction and whole lifts

Exact atom convergence gives \(m=n/2+o(n)\) copies of the positive integer and \(h=o(n)\) remaining positive roots in each list.
Removing the monic integral linear factors gives the integral residual generating polynomial with constant term one.
Subtracting the two weighted prime estimates at \(9n/10\) and \(4n/5\) cancels the constant and leaves \(\log(9/8)+o(1)>0\).
For such a prime both denominator factorials in \(\binom nj\) avoid it on \(n/4\le j\le n/3\), and the numerator contains it once.
Each list satisfies \(h<j<m\) and \(m+h<\ell\) eventually, so the binomial normalization and all factors cleared in (18) are units.
The ratio of binomials gives exactly the falling product in \(j\) and the complementary factors \(m-j+i\).
Evaluation at zero leaves \(\prod_{i=1}^h(m+i)\ne0\), including the empty product for \(h=0\).
The two polynomials in (18) therefore vanish on a union of only \(o(n)\) of the \(n/12+O(1)\) distinct residues, all eventually within rank.
A surviving index violates the necessary coefficient divisibility.
If concentration failed uniformly along a subsequence, a scalar limit would be positive by the rank bound and an integer by conjugacy, with exact proportion tending to one.
The alternative of two nonscalar limits has just been excluded.

Each lifted quadratic contributes zero for \(0\le x\le4\) and exactly the displayed positive inverse hyperbolic cosine for \(x>4\), with multiplicities.
The removed factors at zero give only roots at \(-1\).
Monicity forces any clearing scalar to be integral, and its contribution \(\log|N|\) forces \(|N|=1\) eventually for measure tending to zero.
Descending through the distinct top degrees \(r+j\) then recovers integral \(f\), and nonnegativity of each summand forces the largest root bound.
The conclusion allows \(o(n)\) exceptional roots and gives no estimate for vanishing rank density or a separately extracted integral factor.
This review makes no Task completion judgment.

### Source scope

I found the cited evidence sufficient for the uses below.
I checked the mathematical bodies of C1003 v2 and C904 v341 at the indicated passages and verified the adapted steps directly.
Their decisions and prior reviews identify the precedents and supply no verdict on the multiplicative argument.
I used the listed local source records for the precise statements, conventions and inspection limits.
In particular Sha23 applies on closed disks with strict boundary inequality, Hun74 applies over the integers and Enc26 applies after affine rescaling.
The attribution to BBL09 permits a convex disk when the diagonal degree drops.
The centered Hay59 formula and its boundary argument justify the one-variable deduction under the Den09 normalization, including roots on the circle.

I also inspected the rendered pages of Zho15 v3 and Dus10 v1 indicated below and compared the five cited passages of AFPU24 v2 with its source unit.
At \(z=-d_\mu(y)\), Zhong's \(\eta_\mu(1/z)=(y-1)/y\) gives \(\Sigma_\mu=y/((1-y)d_\mu(y))\) at that argument.
The AFPU24 convention gives \(S_\eta(-u)=(1-u)t_\eta/u\), with finite ratios through \(r\) and limiting comparison only for \(0<u<\alpha\).
Both comparisons agree with the direct derivation.
I accepted Dus10 Theorem 6.11 at statement level for arguments eventually exceeding \(2974\).
The numerical verification in Dus10 and full external proof audits lie outside my inspection.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction context](../../claims/Yin_C_G1011_v4.md#origin) | I distinguished the additive precedent from the multiplicative claim. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G1011_v4.md#statement) | I checked the ranks, varying inputs, integrality, conditional classification and realization. |
| [Finding](#finding) | [Real pencil](../../claims/Yin_C_G1011_v4.md#bounds) | I checked the permutation formula, all real specializations, monotonicity and uniform bounds. |
| [Finding](#finding) | [Exact proportions](../../claims/Yin_C_G1011_v4.md#atoms) | I checked conjugate masses, rational output at zero and the full mean. |
| [Finding](#finding) | [Integral limits](../../claims/Yin_C_G1011_v4.md#integral) | I checked the average excess, reflected discriminant estimate, cutoff limits and (8). |
| [Finding](#finding) | [Negative axis](../../claims/Yin_C_G1011_v4.md#inverse) | I checked the interior probability estimates, differentiation of the rates and (9). |
| [Finding](#finding) | [Analytic branches](../../claims/Yin_C_G1011_v4.md#sector) | I checked the invariant annular sector, simple fixed point, inverse germs and exact angles. |
| [Finding](#finding) | [Positive atoms](../../claims/Yin_C_G1011_v4.md#positive) | I checked (13), the possible pairs and strict residual mass. |
| [Finding](#finding) | [Input maxima](../../claims/Yin_C_G1011_v4.md#upper) | I checked continuation above four, exclusion of support, (14) and conjugacy. |
| [Finding](#finding) | [Zero endpoint](../../claims/Yin_C_G1011_v4.md#lower) | I checked the competing singularities, every rank case and the mass identity at one. |
| [Finding](#finding) | [Bernoulli input](../../claims/Yin_C_G1011_v4.md#projection) | I checked reciprocal scaling, positivity of the subtracted transform and (15)–(16). |
| [Finding](#finding) | [Rational inversion](../../claims/Yin_C_G1011_v4.md#mobius) | I checked atom finiteness, both inverse constructions and recovery of the laws. |
| [Finding](#finding) | [Rational realization](../../claims/Yin_C_G1011_v4.md#example) | I checked the support and negative inverse without assuming (7) for this output. |
| [Finding](#finding) | [Prime exclusion](../../claims/Yin_C_G1011_v4.md#prime) | I checked the prime interval, all units in (18), residue counts and the subsequence argument. |
| [Finding](#finding) | [Whole lift](../../claims/Yin_C_G1011_v4.md#limits) | I checked the total measure, clearing scalar, descending coefficients and scope limits. |
| [Finding](#finding) | [C1003 v2 pencil](../../claims/Yin_C_G1003_v2.md#bounds) | I checked the rescaling by the positive leading coefficient and the last-root comparison. |
| [Finding](#finding) | [C1003 v2 limits](../../claims/Yin_C_G1003_v2.md#integer) | I checked quantile extraction, exact roots and (5) after translating the integral output by two. |
| [Finding](#finding) | [C1003 v2 simple root](../../claims/Yin_C_G1003_v2.md#analytic) | I checked the simple fixed point principle and the new sector hypotheses separately. |
| [Finding](#finding) | [C1003 v2 boundary](../../claims/Yin_C_G1003_v2.md#edges) | I checked reflection and the inverse-square argument with the multiplicative angle bounds. |
| [Finding](#finding) | [C904 v341 reflection](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the pointwise distance and smoothing identities independently of the embedding estimates. |
| [Finding](#finding) | [C1003 v2 adoption](../../claims/Yin_C_G1003_v2.md#decision-almost-scalar-input) | I confirmed the selection of the additive argument and R2963. |
| [Finding](#finding) | [R2963 precedent](Yin_R_G2963_v1.md#finding) | I checked the recorded scope of the pencil, integral limit, fixed point and boundary arguments. |
| [Finding](#finding) | [C904 v341 adoption](../../claims/Yin_C_G0904_v341.md#decision-coefficient-dimension) | I checked which fixed argument and review cover the cited reflection calculation. |
| [Finding](#finding) | [R2954 precedent](Yin_R_G2954_v1.md#finding) | I checked the recorded treatment of the reflected pair and smoothing inequality. |
| [Finding](#finding) | [MSS15 v2 Definition 1.4](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched ordinary signed coefficients and the single binomial factor in (4) at dimension \(n\). |
| [Finding](#finding) | [MSS15 v2 Theorem 1.6](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the attribution for nonnegative roots and verified the stronger real pencil locally. |
| [Finding](#finding) | [MSS15-U001 (3)](../literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | I checked coefficientwise necessity for integral output after removal of zero factors. |
| [Finding](#finding) | [BBL09 v2 Theorem 4.6](../literature/BBL09/readme.md#disk-coincidence) | I checked the convex disk attribution for symmetric multi-affine polynomials of possibly smaller degree. |
| [Finding](#finding) | [Sha23 Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict disk comparisons for both the pencil limit and the homotopy count with multiplicity. |
| [Finding](#finding) | [Hun74 Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for monic rational factors of monic integral polynomials. |
| [Finding](#finding) | [Enc26 approximation](../literature/Enc26/readme.md#uniform) | I checked uniform approximation on a rescaled compact interval for weak convergence and moment uniqueness. |
| [Finding](#finding) | [AP16 v2 section 2.3](../literature/AP16/Yin_U001.md#transforms) | I checked the sign and probability normalization of the Cauchy transform. |
| [Finding](#finding) | [Zho15 v3 section 2.2](../../literature/pdf/Zho15--arxiv-v3.pdf#page=4) | I checked the definitions, (2.5) and subordination statements (1)–(3) for comparison only. |
| [Finding](#finding) | [AFPU24 v2 finite ratios](../literature/AFPU24/Yin_U001.md#ratios) | I checked Definition 6.1 and Proposition 6.7 with zero multiplicities \(n-r\) and \(n-s\). |
| [Finding](#finding) | [AFPU24 v2 negative arguments](../literature/AFPU24/Yin_U001.md#negative) | I checked section 2.4.3, Theorem 1.1 and Proposition 7.8 at the common interior arguments for comparison. |
| [Finding](#finding) | [Dus10 v1 Theorem 6.11](../literature/Dus10/readme.md#weighted) | I checked the two error bounds on page 10 and their subtraction for the required prime. |
| [Finding](#finding) | [Den09 v1 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09-U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and unit-circle zeros. |
| [Finding](#finding) | [Hay59 Part I section 1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen signs and boundary integrability in the cited evidence. |
