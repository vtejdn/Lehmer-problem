---
author: Yin
---

# Independent review of the rounding obstruction in C1025 v8

## Finding

I found no gap in the deduction of both divergences in (3) from the indicated inputs.
This finding remains conditional on the root and lift inputs from C1025 v6, which had no selected assessment when checked.
The selected decision for C1025 v7 establishes the regularity implication in precisely the form used here.
The real determinant upper bound in v6 is used for comparison only.
The obstruction concerns (2) for the specific product (1) at fixed positive measure.
For this family the unrestricted choice \(J_*=0\) has bounded normalized cost.
The general Lehmer problem remains open.

Sheng Yin is the human record author.
At 2027-01-01T11:14 UTC I completed this intermediate review as a separately delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1025_v8.md` at SHA-256 `EE068C80BC5EE912C36D431C8FBE77973F3D9F79BD7757D87C70196D6F93CECC`.
I received the fixed input, the mathematical scope, the delegated startup facts and the review questions.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories and prior findings withheld.
I then checked the relevant input decisions, selected reviews and local source evidence.
I used no development dialogue or author defenses.
My review of v6 and v7 is limited to the inputs used here, and I give no Task verdict.

### Polynomial and lift

The coefficients agree with the first row of McM02, published Table 6 on p. 180.
Expanding \(t^5f(t+t^{-1})\) recovers them.
Modulo two the quintic has no root and has remainder \(x\) modulo the unique irreducible quadratic, so the primitive factor argument of v6 applies.
I recomputed the five pairs of endpoint signs by integer substitution in \(10^{15}f(m/1000)\), obtaining \((-,+),(+,-),(-,+),(+,-),(-,+)\).
They give distinct real roots and four negative images of \(x_5^2-4\), excluding a square in the totally real quintic field.
Thus the exterior root \(\alpha\) has degree ten and \(1.1<\alpha<2\).
A proper factor of \(t^p-\alpha\) of degree \(j\) over \(\mathbb Q(\alpha)\) gives an element of that field with \(p\)-th power \(\alpha^j\).
Coprimality gives a \(p\)-th root of \(\alpha\) in \(\mathbb Q(\alpha)\).
Its monic integral minimal polynomial has degree at most ten and coefficient sum at most \(3^{10}\) by the conjugate bound two.
Finitely many such roots account for only finitely many primes since their moduli must be \(\alpha^{1/p}\).
The \(p\) exterior roots each contribute \(\log(\alpha)/p\) to total measure, with leading term \(\log 1=0\).

In (1) Cauchy–Schwarz bounds the denominator below by one on the given radial data.
Conjugation and inversion permute the factors, and at each root its own kernel equals one.
The Laurent radius is at most \(db(M-1)=(1/10+o(1))d^5<s\).
Distinct roots therefore give polynomial division with \(\deg J_{\mathbb R}\le 2s-d=2u\).
Rotation through \(2\pi/p\) permutes each orbit, and \(u=pn\) with \(n=5(d^4-1)\).
Consequently \(-X^{-u}J_{\mathbb R}=H(t)(1-v(t))\) is a real Laurent polynomial invariant under \(t\mapsto t^{-1}\) and supported on \([-n,n]\).
For the comparison in v6, \(0\le V\le1\) and orthogonality give \(\int V^2\,d\nu\le d/M\).
Outside the arcs of radius \(2\pi/M\) the bound \(d4^{-b}(M/2)^d\) decays exponentially.
On their union of mass \(\delta\le2d/M\), integrating the centered logarithmic majorant costs at most \(d\delta(1+\log(1/\delta))=O((\log d)^2/d)\).
The single complex embedding upper estimate applies since \(P(0)=1\) and the lift and denominator have no common zero.

### Rounding and determinant

For each admissible sequence one can bound the maximum in (2) by \(1/2+\varepsilon_p\), where \(\varepsilon_p\ge0\) tends to zero uniformly over indices and embeddings even if the field degrees grow.
On a tail the radius is at most \(0.55\).
If the real center is within distance strictly less than \(0.44\) of an integer, subtracting that integer bounds every conjugate modulus by \(0.99\).
At distance at least \(0.44\), the real center is within \(0.06\) of a half integer.
The product of differences from its two neighboring integers then has conjugate moduli at most \(0.61^2+1/4<1\).
In each case the field norm is an integer of modulus less than one, so one of the differences vanishes.
This forces integral coefficients, with zero forced at every prescribed zero.
The minus sign and shift in \(J_*=-X^uD(X^p)\) preserve the error bound on each \(d_j\) with no relation required between the two signs of \(j\).

Factoring out \(P\) almost everywhere gives \(T(Y_*,P)=\mu+\int\log^+|H-D|\,d\nu\) by the measure preserving power map.
The simple poles have integrable logarithmic singularities, and \(|D|\le2\max(|H|,|H-D|)\) gives (4).
The roots of the monic \(P\) are distinct units, \(\deg Y_*\le d+2u=\ell\) and \(\prod_\gamma Y_*(\gamma)=(\prod_\gamma\gamma)^s=1\).
Extension to a splitting field preserves the embedding mean.
The formal triangular matrix and complex adjoint agree with C904 v343, whose complementary determinant leaves \(N-d-\ell=\ell\) full columns and zero logarithmic resultant cost.
Thus \(Q_N/\ell\ge T\).
For \(J_*=0\), its upper estimate gives \(Q_N/\ell\le(2+d/\ell)(\int\log^+|P_0|\,d\nu+\frac12\log 2)\).

### Residues and concentration

At \(\theta_i\) the reciprocal derivative of \(f(2\cos x)\) gives \(-1/(2\sin\theta_i f'(x_i))\), and the opposite pole has the negative of this residue.
For each proposed interval \((l/1000,h/1000)\) in (5), let \(L,U\) be the lower and upper integer numerators in the displayed bounds for \(A_i^{-2}\).
I verified \(Lh^2>10^{36}>Ul^2\) by exact integer arithmetic for all four pairs.
In particular \(A<0.664\), \(A-2A_4>0.552\) and the fourth amplitude is strictly smallest.
In the splitting field, sending one selected neutral root to \(\alpha\) sends its omitted inverse to \(\alpha^{-1}\).
All other selected roots remain on the circle, and a torsion product still has modulus one after conjugation.
Taking absolute values forces each exponent to vanish separately.
The geometric character sums and qualitative product Fejér approximation give joint uniform distribution for the four fixed angles.

For each neutral orbit the nearest angular distance in \(X\) is \(|x|/p\) and every other distance is at least \(\pi/p\), including at a tie.
A fixed separation in the \(t\) variable gives a lower bound of order \(1/p\) for the distances in a different neutral orbit.
The two radial orbits have denominator at least \(e^{(M-1)\mu/p}/M^2\) before the power \(b\).
Summing the resulting bounds over at most \(d\) omitted factors still gives a superpolynomially small error since \(M/p\) grows like \(d^2/\log d\).
The inequality \(0\le1-\prod(1-k_i)\le\sum k_i\) for \(0\le k_i\le1\) retains the full vanishing factor \(1-K\) on each arc.

The mean square difference of the two uniform indices is \((M^2-1)/6\), giving the quadratic bound and the coefficient \(1/12\) in the rescaled expansion.
For \(w=Sx\) with \(|w|\le\sqrt b\), the cosine lower bound gives Gaussian decay and Taylor's remainder is \(O(w^4/b^2)\) before exponentiation on bounded \(w\) intervals.
The weighted difference in (6) is dominated in this variable by \(O(|w|)\) near zero and \(O(e^{-c w^2}/|w|)\) beyond one for some \(c>0\).
On \(1\le M|x|/p\le2\pi\) the limiting sinc modulus has maximum strictly below one, and beyond this range the geometric bound is at most \(1/2\).
The remaining weighted error is exponentially small in \(b\) times \(O(1+\log(M/p))\), since the Gaussian tail begins at \(\sqrt b\).
These estimates also give \(\int K\,dx=O(1/S)+o(1)\).

### Fourier coefficients and modulated limit

On each pole arc, splitting the integral of \(\min(1,S^2x^2)/|x|\) at \(1/S\) costs \(O(1+\log S)\).
Thus the error from the other kernels still tends to zero there.
Removing the local cotangent leaves a bounded function, whose product with \(K\) has vanishing integral norm.
The last bound of (6) treats the singular part and off the arcs all Gaussian corrections are uniformly small.
This proves the integral norm comparison with the combined expression (7), including cancellation at the poles.

The full circle mean of \(\sin(jx)\cot(x/2)\) against \(dx/(2\pi)\) is one for \(j>0\), including \(j=1\).
Using \(e^{-ijx}\) therefore gives the symmetric principal value coefficient \(-i/2\) for the half cotangent.
In the Gaussian term the error from replacing it by \(1/x\) integrates to \(O(S^{-2})\).
The transformed principal value is \(-i/\pi\) times the sine integral in (8), up to a tail bounded by \(\pi^{-1}\int_{\pi S}^{\infty}e^{-w^2/12}\,dw/w\).
Translation and subtraction give \((-i/2)E(j/S)e^{-ij\theta}\) per unit residue.
Pairing the poles gives \(-h_{\theta_i}\sin(j\theta_i)E(j/S)\).
All integral norm errors are uniform in \(j\), the fixed smooth remainder gives \(O(1/j)\) by periodic integration by parts, and the odd principal values vanish at zero frequency.

Gaussian moments dominate differentiation, and the boundary term in the integration by parts for \(C'\) vanishes at both ends.
Thus \(C'=-6tC\) and \(E'=-2\sqrt{3\pi}\,e^{-3t^2}/\pi\).
The quadrant integral gives \(\int_0^\infty (-E')\,dt=1\), so \(E\) decreases from one to zero and stays positive at finite arguments.
Here \(S\) has order \(d^{5/2}/\sqrt{\log d}\) and \(n/S\to\infty\).
Equation (8) bounds the coefficients uniformly, and \(AE(C_0)<1/4\) forces \(|d_j|<1\) for \(|j|>C_0 S\) on a tail, proving (9).

On each compact subinterval of \(0<j/S<\infty\), the difference \(g_j-E(j/S)F_j\) tends uniformly to zero.
Differences of prefix sums with endpoints \(\lfloor aS\rfloor,\lfloor bS\rfloor\), divided by \(S\), give \(b-a\) times the phase mean.
Uniform continuity then gives the joint limit with Lebesgue measure in position.
Translating the phases gives the law of \(Z\), which is atomless by conditioning on three angles.
The closed threshold bands admit continuous majorants supported on bands of twice the width.
Their product measures tend to zero by integration of the sections, with bounded weights on compact intervals.
Outside a fixed band the approximation error plus \(\varepsilon_p\) eventually falls below the band width.
Since \(A<1\), the only possible integer is zero below threshold and the sign of \(F_j\) above it for positive indices.
This accounts also for choices allowed by a vanishing enlargement and all ties.
The interval of rescaled length \(\eta\) at zero costs \(O(\eta+S^{-1})\).
For negative indices the real targets agree at opposite indices and the modulating factors have opposite signs, giving the negative half of (10) even for unrelated choices.
Atomlessness and bounded convergence give continuity of \(\Phi\), and \(AE(t)<1/2\) eventually gives compact support.

### Interior singularity and use of regularity

The two inverse branches for \(W_i\) each contribute half the displayed arcsine density.
For \(0<v<r_*\), the Jacobian \(v^3\) and four square root factors \(v^{-1/2}\) leave precisely \(v/\pi^4\) in (11).
On compact subintervals every derivative of the integrand is bounded by a constant times \(\prod y_i^{-1/2}\), integrable by eliminating a coordinate at least \(1/4\) on each of four regions.
Near \(r_*\) only the vertex \(y_4=1\) can be singular.
Writing \(w=1-y_4\) gives the Jacobian \(w^2\) and hence the factor \(w^{1/2}\) after integrating the three small coordinates over the rescaled triangle.
The integral of the remaining product of inverse square roots over that triangle is finite and positive.
For \(r_*/2<v<r_*\) the remaining ratio \(w^{1/2}/\sqrt{r_*-v+vw}\) is bounded.
Differentiation of the fourth denominator contributes an integrand bounded below by \(c/w\) on \(r_*-v\le w\le1/2\), since \(y_4\ge1/2\) and \(r_*-v+vw\le(1+r_*)w\).
All other derivative terms are nonnegative.
Thus \(D_0\) stays bounded and \(D_0'\) tends to positive infinity from the left.

Since \(a(0)>r_*\), \(a'=E'/(2E^2)<0\) and \(a(t)\to-\infty\), there are two finite crossings \(0<t_0<t_1\).
For \(t_0<t<t_1\), symmetry doubles the positive tail, giving the integral of \(2(A-v)D_0(v)\) from zero to \(a(t)\).
This is positive and smooth.
In its second derivative the coefficient \(2(A-a)(a')^2\) of \(D_0'(a)\) tends to a strictly positive number, and the terms involving \(D_0(a)\) stay bounded.
Hence \(\Phi''(t)\to+\infty\) as \(t\downarrow t_0\).
No density formula above \(r_*\) is needed.

A nonnegative continuous test supported inside this interval with positive integral forces \(D\ne0\) eventually.
Apply v7 with polynomial \(D\), field \(\mathbb Q\), support constant \(C_0\) and scale \(S\).
Bounded coefficients on (9) give \(\sum |d_j|=O(S)\).
The weights \(ih_{\theta_i}/2,-ih_{\theta_i}/2\) at phases \(e^{i\theta_i},e^{-i\theta_i}\) give exactly \(F_j\).
The resulting limit is \(\operatorname{sgn}(t)\Phi(|t|)\), with at most one discontinuity.

I checked how v7 obtains the endpoint condition used here.
Under a fixed height bound C904 v284 applies to \((D,1)\) with finite maxima one and support differences of size at most \(2C_0S\).
Clearing eight denominators preserves bounded term counts and exponents of order \(O(S)\).
In v7 the distinct nodes give a nonzero Vandermonde moment maximum.
Interpolation at the coalescing nodes gives uniform convergence on compact sets by the divided difference estimate, and the normalized absolute coefficient sum controls the integrated error.
Tests avoiding the finite numerator limit set then give the shifted differential identity.
Its earliest surviving translate has a nonzero differential operator.
On intervals shorter than each positive delay the earlier terms supply a smooth forcing after subdivision at shifted endpoints.
The moment argument gives a polynomial after repeated integration, and boundedness followed by successive differentiation gives finite one-sided limits of all derivatives.

Any bounded-height subsequence would retain (10) and this finite partition conclusion.
There would be a right neighborhood of \(t_0\) containing no further partition point.
Whether \(t_0\) is interior to a piece or itself a partition point, the second derivative would have a finite right limit.
The blowup rules out every such subsequence, so \(T(D,1)\to\infty\).
Equation (4) and the determinant lower bound give the two limits claimed.

### Evidence and limits

During this review v7 acquired a selected proved decision with unchanged mathematical text.
I verified the pre-assessment hash against R3282 and R3284 and checked their coverage of the one-sided limits and subsequence criterion.
I checked the selected proved decisions of C904 v343 and v284 and the relevant coverage of R2961 and R2221.
For both C904 files the mathematical text preceding the decisions reproduces the reviewed hash with LF endings and a single terminal newline.
For C345 v674 I checked the selected decision and the independence argument covered by R562 v811.
Only the splitting field argument enters v8.
I accepted the fixed determinant and sparse representation estimates at the scopes below without repeating the full chain of earlier results.

I used local inspection evidence for the source statements and conventions without a new audit of the originals.
Den09 supplies the probability normalization and the recorded deduction from Hay59 supplies the root sum including boundary zeros.
The qualitative approximation in Tao10 suffices independently of the disputed Lipschitz rate.
I used the full circle definition at the top of Sha23 p. 97 and the nonnegative product theorem in the preliminary Tao11, avoiding the respective display errors.
I found no unresolved source issue affecting these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v8 context](../../claims/Yin_C_G1025_v8.md#origin) | I distinguished the kernel completion from the separate partial fraction construction. |
| [Finding](#finding) | [C1025 v8 statement](../../claims/Yin_C_G1025_v8.md#statement) | I checked (1)–(3), the simultaneous field quantifier, the two bounded comparisons and the precise obstruction. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G1025_v8.md#reduction) | I checked the two norm arguments, the residue class, both coefficient signs, (4) and the matrix length. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G1025_v8.md#residues) | I checked the exact intervals, residues, amplitude bounds (5), smooth remainder and phase independence. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_G1025_v8.md#kernels) | I checked the interference bounds, periodic representatives, quadratic estimate and both integrals in (6). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G1025_v8.md#coefficients) | I checked the integral error in (7), principal values, signs, all frequencies in (8), the Gaussian transform and (9). |
| [Finding](#finding) | [Profile](../../claims/Yin_C_G1025_v8.md#profile) | I checked the position and phase limit, threshold bands, ties and independent negative indices in (10). |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G1025_v8.md#threshold) | I checked the density and Jacobians in (11), the derivative bounds, both crossings and the one-sided divergence. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1025_v8.md#conclusion) | I checked nonvanishing, all hypotheses of v7, the finite partition contradiction and both resulting limits. |
| [Finding](#finding) | [C1025 v6 statement](../../claims/Yin_C_G1025_v6.md#statement) | I checked the hypotheses, scales, embedding convention and real comparison in (2). |
| [Finding](#finding) | [C1025 v6 costs](../../claims/Yin_C_G1025_v6.md#costs) | I checked the one-embedding determinant bound for the real comparison. |
| [Finding](#finding) | [C1025 v6 lift](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the kernel normalization, product, support, symmetry, divisibility and real upper estimate. |
| [Finding](#finding) | [C1025 v6 roots](../../claims/Yin_C_G1025_v6.md#roots) | I checked the quintic, all five sign changes, the degree argument, large prime substitutions and fixed measure. |
| [Finding](#finding) | [C1025 v7 statement](../../claims/Yin_C_G1025_v7.md#statement) | I checked the application of (1) and (2) to eight phases and the required finite endpoint limits. |
| [Finding](#finding) | [C1025 v7 denominators](../../claims/Yin_C_G1025_v7.md#sparse) | I checked the height and support inputs to the sparse representation and the fixed number of modulations. |
| [Finding](#finding) | [C1025 v7 translates](../../claims/Yin_C_G1025_v7.md#translations) | I traced the moment normalization, interpolation and passage to the shifted identity. |
| [Finding](#finding) | [C1025 v7 local regularity](../../claims/Yin_C_G1025_v7.md#local) | I checked how the integrated identity gives derivative limits at both ends. |
| [Finding](#finding) | [C1025 v7 partition](../../claims/Yin_C_G1025_v7.md#intervals) | I checked the earliest translate and finite subdivision with positive delays. |
| [Finding](#finding) | [C904 v343 comparison](../../claims/Yin_C_G0904_v343.md#statement) | I checked (1)–(3) with denominator degree d, both lifts and resultant one. |
| [Finding](#finding) | [C904 v343 volumes](../../claims/Yin_C_G0904_v343.md#graph) | I checked the formal triangular quotient, constant term and complex Gram convention. |
| [Finding](#finding) | [C904 v343 upper bound](../../claims/Yin_C_G0904_v343.md#upper) | I checked the single embedding contraction for the two bounded comparisons. |
| [Finding](#finding) | [C904 v343 lower bound](../../claims/Yin_C_G0904_v343.md#complement) | I checked the resultant rows and the surviving full columns at the required length. |
| [Finding](#finding) | [C345 v674 phases](../../claims/Yin_C_G0345_v674.md#discrepancy) | I checked the automorphism argument with one member of each inverse pair and its torsion extension. |
| [Finding](#finding) | [C904 v284 representation](../../claims/Yin_C_G0904_v284.md#statement) | I checked the term and difference-set bounds of (2)–(3) used through v7. |
| [Finding](#finding) | [McM02 Table 6](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | I matched the coefficients of the first polynomial on printed p. 180. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in Section 1 of the first preprint version. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the recorded deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the cited treatment of boundary zeros in Part I, Section 1.2, (1.2). |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 for monic rational factors in v6. |
| [Finding](#finding) | [Tao10 approximation](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked qualitative approximation on the fixed four-dimensional torus in the proof of Proposition 9. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the full circle convention for the coefficients of (7) and (8). |
| [Finding](#finding) | [Tao11 product integration](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 for the nonnegative threshold indicators and the density calculation. |
| [Finding](#finding) | [Tao11 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | I checked the common integrable bounds used for the bands and continuity of the profile. |
| [Finding](#finding) | [R2961](Yin_R_G2961_v1.md#finding) | I verified prior coverage of the upper and lower determinant comparisons in C904 v343. |
| [Finding](#finding) | [R562 v811](Yin_R_G0562_v811.md#finding) | I verified prior coverage of multiplicative independence in C345 v674. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I verified prior coverage of the bounded sparse representation and support bound in C904 v284. |
| [Finding](#finding) | [R1835 Fourier evidence](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded negative exponential and integration limits at the top of Sha23 p. 97. |
| [Finding](#finding) | [C1025 v7 scope](../../claims/Yin_C_G1025_v7.md#limits) | I checked that the obstruction uses derivative blowup and establishes divergence without a rate. |
| [Finding](#finding) | [R3282](Yin_R_G3282_v1.md#finding) | I verified coverage of the finite one-sided derivative limits for the fixed v7 input. |
| [Finding](#finding) | [R3284](Yin_R_G3284_v1.md#finding) | I verified coverage of v7 for each bounded-height subsequence with the same weak limit. |
