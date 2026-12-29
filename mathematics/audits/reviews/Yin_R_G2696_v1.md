---
author: Yin
---

# Independent review of the two sharp bounds for inverse pairs with independent angles

<a id="finding"></a>
## Both estimates hold uniformly in the length and the weights

At 2026-12-29T16:08 UTC I found no mathematical gap in the statement or proof of [C981 v1](../../claims/Yin_C_G0981_v1.md#statement), including (1)–(7) and the extremal assertions.
The reviewed candidate before assessment had SHA-256 `CA265EE6B6B747E067A81718860F771C47FF6FA33FF6C8BA6EA2776AAF17D1A8`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate context and took no part in developing the argument.
I received the fixed candidate and the review instructions without development discussion or author defenses.
I formed and reported my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld, then checked the selected decisions and earlier findings for those inputs.

### The common evaluation point

Homogeneity reduces any nonzero finite real list to unit Euclidean norm.
Conjugating either argument of \(L_w(z)\) changes its sign, so folding the evaluation point gives \(dt/\pi\) and each conditional distribution is symmetric.
Independence applies at fixed \(t\), before averaging over the shared point.
For \(0<t<\pi\) the fractional linear map has nonzero determinant and takes the boundary to the extended real line, with the pole at \(\bar z\).
Its value at zero lies above the real axis, which determines the image half-plane.
The two analytic functions are bounded by \(e^{\pi |u|}\) for each fixed real \(u\).
After conjugating the second boundary mean and applying the stated weights, the coefficient of \(e^{iuY}\) is \(2\cosh((\pi/2-\gamma)u)=2\cosh(\pi u/2)\) for either boundary argument.
The values at zero give \(2\cosh((\pi/2-t)u)\).
The logarithmic singularities have finite second moments, so the quadratic coefficient \(-t(\pi-t)/2\) gives the claimed variance.
The normalized sum has the same conditional variance by independence and hence conditional first absolute moment at most \(\sqrt v\).
The excluded endpoints have measure zero.
The shifted half-angle is uniform modulo \(\pi\), giving the stated cotangent density and hence (3) by the total interval length \(4\sinh y\) for \(0\le y\le1\).

### Curvature and the endpoint values

Differentiation gives the displayed \(H''\), with \((\tanh x-x/\cosh^2 x)'=2x\tanh x/\cosh^2 x\).
The limit of \(-H''(s)\) at zero is \((b^4-c^4)u^4/6\).
Thus strict concavity extends to zero, and the chord and tangent there give (5) since \(\sum_i p_i=1\).
Strict Jensen inequality gives the unique maximizing vector of squared weights at each fixed length, including lists with zero entries in the comparison.
The Laplace integral for (6) has nonnegative integrand \(y e^{-yu}(1-\cos u)\), whose integral in \(u\) is \(1/(1+y^2)\) for \(y>0\).
Scaling and nonnegative integration therefore preserve the factor \(1/\pi\) for the half moment.
The conditional characteristic function is positive and equals \(e^{-Q}\) even for mixed signs, so the strict comparisons survive integration.

For one weight the exponents of a character on \((z\bar w,zw)\) pull back to \(j+l,l-j\), which vanish together only for the trivial character.
The two logarithms consequently have product law and half their mean absolute difference equals the mean positive difference.
Folding gives the quantile \(\log(2\sin(\pi u/2))\).
The radially damped cosine series converges in \(L^2\) by square summability and its pointwise limit away from the singularity identifies the limit.
Pairing with \(2u-1\) gives \(4\pi^{-2}\sum_{k\ {\rm odd},\,k>0}k^{-3}=c_1\).
At the upper endpoint integration by parts gives \(\sqrt{v/(2\pi)}\) with vanishing boundary terms.
The area \(\int_0^\pi\sqrt{v}\,dt=\pi^3/8\) then yields \(c_\infty\) after probability normalization.

### Uniformity of the two errors

On the stated rectangle the limit of \(-H''\) at zero is uniformly positive and the extension is continuous in all three variables.
The chord and tangent errors for constant curvature of magnitude \(m\) are \(ms(1-s)/2\) and \(ms^2/2\), respectively.
Bounding the curvature on both sides and summing gives the two lower bounds because \(0\le Q\le vu^2/2\) keeps the absolute derivative of the exponential bounded away from zero there.

For \(p\ge1/2\), averaging over the two signs of \(Y\) gives \(\max(\sqrt p\,|Y|,|Z|)\).
After subtracting \(\mathbb E|Y|\), the discarded term is nonpositive.
Conditioning on \(Z\) and using (3) bounds the remaining expectation by a constant times \(\mathbb E Z^2/(\sqrt p\sin t)\).
This is \(O(1-S)\) since \(v/\sin t\) stays bounded and \(S\le p\).
For \(p<1/2\) the endpoint bounds suffice since \(1-S>1/2\).

In (4) the quadratic error for \(f\) costs at most a constant times \(p_i^2 u^4\int_c^b r^3\,dr\), and the integral is \(O(v)\).
The mass of entries with \(p_i>2S\) is at most \(\sum_i p_i^2/(2S)=1/2\).
On the remaining entries \(1+r u\sqrt{p_i}\le1+b u\sqrt{2S}\), giving the lower estimate for \(Q\) in (7).
Up to \(S^{-1/2}\) the exponential difference divided by \(u^2\) integrates to \(O(S/\sqrt v)\) by the substitution \(u\sqrt v\), and \(1/\sqrt v\) is integrable at both endpoints.
Above that cutoff the average of \(e^{-c_1'vu/\sqrt S}\) is \(O(\sqrt S/u)\) since \(v\ge(\pi/2)\min(t,\pi-t)\).
The resulting tail is \(O(S^{3/2})=O(S)\).
Thus \(S=1\) characterizes a single nonzero weight and \(p^2\le S\le p\) proves the stated sequence criterion, with equal weights of increasing length realizing the upper limit.

### Sources and limits

I checked the Haar calculation directly and compared it with the earlier reviews at the scopes below.
The source links supply the required normalization and logarithmic integral, and I found no unresolved source dependency in this proof.
I did not recheck the arithmetic convergence, conductor estimates or other results of those earlier Claims.
This review covers the independent Haar model only and establishes neither independence of algebraic conjugates nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C981 v1 statement](../../claims/Yin_C_G0981_v1.md#statement) | All nonzero finite real lists, shared evaluation point, both absolute comparisons and all extremal conclusions. |
| [Finding](#finding) | [Conditional law](../../claims/Yin_C_G0981_v1.md#law) | Folding, boundary means, variance and concentration in (2)–(3). |
| [Finding](#finding) | [Extremal comparisons](../../claims/Yin_C_G0981_v1.md#extremes) | Curvature, independence, (4)–(6), both constants and fixed-length equality. |
| [Finding](#finding) | [Stability](../../claims/Yin_C_G0981_v1.md#stability) | Rectangle estimates, dominant weight, (7), averaged tails and limiting criterion. |
| [Finding](#finding) | [C904 v287 inverse pair](../../claims/Yin_C_G0904_v287.md#inverse) | Circle logarithm, product Haar transformation and half moment only. |
| [Finding](#finding) | [C147 v22 notation](../../claims/Yin_C_G0147_v22.md#profile) | Definition of the circle logarithm and value of the constant. |
| [Finding](#finding) | [C147 v22 integral](../../claims/Yin_C_G0147_v22.md#constant) | Folded quantile and product Haar positive part only. |
| [Finding](#finding) | [C147 v16 cosine series](../../claims/Yin_C_G0147_v16.md#sign) | Radial damping and square integrability of the logarithm series. |
| [Finding](#finding) | [C904 v287 decision](../../claims/Yin_C_G0904_v287.md#decision-zero-labels-for-one-combination) | Selection of the inverse-pair calculation and its review. |
| [Finding](#finding) | [C147 v22 decision](../../claims/Yin_C_G0147_v22.md#decision-prime-torsion-profile) | Selection of the Haar integral, logarithm series and review. |
| [Finding](#finding) | [C147 v16 decision](../../claims/Yin_C_G0147_v16.md#decision-farey-cost) | Selection of the argument using the integrated logarithm series. |
| [Finding](#finding) | [R2225](Yin_R_G2225_v1.md#finding) | Prior check of the product law and normalization of the half moment. |
| [Finding](#finding) | [R1274](Yin_R_G1274_v1.md#finding) | Prior check of the quantile integral and odd-frequency sum. |
| [Finding](#finding) | [R1268](Yin_R_G1268_v1.md#finding) | Prior use of the integrated square-integrable logarithm series. |
