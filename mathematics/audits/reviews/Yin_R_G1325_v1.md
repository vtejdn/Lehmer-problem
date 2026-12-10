---
author: Yin
---

# Review of optimal circle interpolation and the dyadic grid

On 10 December 2026 at 23:39–23:41 UTC a reviewing agent examined the first four sections of the candidate for G0147 v72 on behalf of Yin.
The agent did not develop this result and received the fixed text without its development discussion, author explanations or previous findings.
After the initial check of the first three sections the reviewer separately checked the added leading-coefficient section, the final uniqueness and phase-loss argument, and the revised infimum and rank wording in the companion paragraph.

<a id="finding"></a>
## The minimum, the discrete error and the fixed-interval test

The four sections establish the exact minimum (1), the uniform additive error in (2), the conjugation-invariant choice in even degree, the conditional fixed-interval criterion via (3), and the arithmetic lower bounds (4).
The minimizing set of nodes in (1) exists.
The companion-operator interpretation uses separate infima over positive definite metrics for the two targets.

### The continuous minimum

For \(|z|=1\), reality and reciprocity give \(z^{-d}F(z)^2=|F(z)|^2\), and similarly for \(G\).
The absence of a common circle root makes \(w\) strictly positive, so \(N=F^2+G^2\), of degree \(2d\) and constant two, has no circle or zero root.
Reciprocal pairing leaves exactly \(d\) roots inside, and conjugation makes the monic polynomial \(D\) on that half real.
On the circle the factorization \(N=cDD^*\) gives \(c>0\), and \(\int\log|D|=0\) gives \(c=K^2\).
The leading coefficient two then gives \(D(0)=\delta=2/K^2\), and all \(d>0\) roots lie strictly inside, so \(0<\delta<1\).
In odd degree two real reciprocal polynomials with constant one would both vanish at minus one, which is already excluded by the hypotheses.

For any distinct nodes the residues at the simple poles of \(D/C_S\) give
\(\sum_{\xi}D(\xi)/(\xi C_S'(\xi))=1-\delta/C_S(0)\).
Its modulus is at least \(1-\delta\), since \(|C_S(0)|=1\).
For the proposed \(C=(D+D^*)/(1+\delta)\), the product \(D/D^*\) is a finite Blaschke product of degree \(d\): the real root multiset ensures that its denominator may pair each root with its conjugate.
Its angular derivative is the sum of \(d\) positive Poisson kernels, of total angular winding \(d\).
The \(d\) solutions of \(D/D^*=-1\) are consequently distinct and simple and form a conjugation-invariant set.
At these nodes \(D(\xi)/(\xi C'(\xi))=(1+\delta)/(\xi B'(\xi)/B(\xi))>0\).
Since \(C(0)=1\), equality holds simultaneously in the triangle and reverse triangle bounds.
Multiplying by \(K\) gives \(K-2/K=2\sqrt2\sinh L\).

Equality in the reverse triangle inequality forces \(C_S(0)=1\) because \(0<\delta<1\).
Such a node polynomial equals its conjugate reciprocal, as both are monic with exactly the same roots, even when the nodes are not invariant under complex conjugation.
The centered boundary function is therefore real.
At a node the derivative of this real function is \(i e^{-id\theta/2}\xi C_S'(\xi)\), so the expression without \(i\) is purely imaginary and nonzero.
Using \(D^*(\xi)=\xi^d\overline{D(\xi)}\) now gives \(a_\xi/\overline{a_\xi}=-B(\xi)\).
Equality in the residue triangle inequality requires all nonzero residues to be positive real since their sum is \(1-\delta>0\).
Thus all the nodes solve \(B=-1\), proving uniqueness among all admissible sets.
For any set with \(C_S(0)=1\), the identity above gives \(|1+B(\xi)|^2=4\sin^2(\arg a_\xi)\le8(1-\cos(\arg a_\xi))\).
The weighted sum of the right side is exactly eight times the normalized objective loss, yielding the stated inequality with its constant and its phase normalization.

### Moving each node onto the prescribed orbit

For \(r=1-t/d\) the maximum of \(|1-u|/|1-ru|\) on \(|u|\le1\) is \(2/(1+r)\), by the maximum principle and the boundary formula in \(\Re u\).
Raising to the \(d\)-th power costs at most \(e^t\).
The constant term becomes \(r^d\delta\), and the same equality construction for \(D_r\) gives the unscaled residue sum \(1-r^d\delta\).
Every contracted root has modulus at most \(r\), so each Poisson kernel is at most \((1+r)/(1-r)\).
The argument advances \(2\pi\) on each consecutive node arc, giving separation at least \(\pi t/d^2\).
The logarithmic derivative of the modulus of each factor of \(D_r\) is at most \(1/(1-r)\), hence the product costs at most \(d^2/t\) per radian.

Every point of \(\Gamma_n\) has exact order \(2n\) and angular covering radius \(\pi/n\).
For angular error \(h\le s/10\), distinct nodes cannot merge.
The shorter arc on either side to the \(k\)-th neighbor is at least \(ks\), and the chord is at least \(2/\pi\) times that arc.
This gives the reciprocal chord sum \(O(\log(2d)/s)\).
Moving both endpoints changes a chord by at most \(2h\), at most \(\pi h/s<1/2\) of its length, so summing the logarithmic changes gives the asserted derivative ratio.
In even degree there is no real node of \(C_r\), since \(D_r^*(\pm1)=D_r(\pm1)\ne0\).
Nearest-point ties can therefore be resolved in conjugate pairs, and injectivity still holds.
The Lipschitz and chord errors are \(O(t)\) in the exponent when \(n\gg d^2\log(2d)/t^2\).
Since \(1-r^d\le t\), this gives the additive \(O(tK)\), even when \(1-\delta\) is small.
An absolute sufficiently small multiple of \(\epsilon\) gives (2), uniformly in the inputs and without division by the original minimum of \(w\).

### Padding and the conditional application

On \(S\), differentiating \(X^n+1=C_S V_S\) gives \(|V_S(\xi)|=n/|C_S'(\xi)|\), and on the other grid nodes \(V_S\) vanishes.
This proves (3) independently of whether \(V_S\) is rational.
The companion update has rank at most one, and in the eigenbasis of the reference companion an invariant positive Hermitian metric assigns independent positive weights to the distinct eigenspaces.
If \(u_i v_i\) are the products of the update coordinates, their absolute values are the residues \(|F(\xi_i)/C_S'(\xi_i)|\).
The norm is \((\sum h_i|u_i|^2)^{1/2}(\sum h_i^{-1}|v_i|^2)^{1/2}\).
Cauchy–Schwarz gives the infimum \(\sum|u_i v_i|\), taking limits of the weights when only one of the two coordinates vanishes.
This also covers a zero update when a target equals the node polynomial.
Conjugate weights may be equal for a real reference, and the two scalar infima are optimized separately.
Adding them gives the stated interval between \(J\) and \(\sqrt2J\) by the pointwise inequalities for the one- and two-norms.

At a reciprocal irreducible nontorsion unit minimum the full square polynomial is monic of equal degree and has twice the positive measure.
Thus a shared root would force equality by irreducibility of \(F\), even if \(G\) had repetitions.
The limiting rate from the predecessor equals \(\frac12(m(F^2+G^2)-\log2)=L\).
A uniform bound on \(L\) bounds the rounded costs by (2) at fixed \(\epsilon\), while bounded costs force bounded \(L\) by (1).
Under gap failure the prepowered monic units from the fixed-interval construction retain degree under every power, have unbounded degrees, and their subsequent \(2^j\)-th powers lie in the specified interval with \(j\to\infty\).
The predecessor gives \(L\ge j\log2\) at each such input, so (1) excludes a uniform upper bound even for arbitrary nodes before imposing the grid.
The sufficient upper bound throughout one open positive interval remains a hypothesis.

### Leading-coefficient bound for every choice of nodes

The polynomial \(X^{d-1-s}U\) has degree \(d-1\) and leading coefficient \(b\).
In its Lagrange representation the leading coefficient of the cardinal polynomial at \(\xi\) is exactly \(1/C_S'(\xi)\).
This gives the displayed identity, with \(|\xi^{d-1-s}|=1\), even if some evaluations vanish.
Monicity of the two targets gives \(\deg(G-F)<d\) when they differ.
The inequality \(|G-F|\le\sqrt2\,w\) therefore gives \(J(S)\ge |b|/\sqrt2\) on every admissible set.
Applying (1) to its minimum gives \(\sinh L\ge |b|/4\).
The full-power congruence gives divisibility by \(2^{j+1}\) of every coefficient, including the actual highest nonzero coefficient if preceding differences vanish.
Substitution yields the constants \(\sqrt2\,2^j\) and \(\operatorname{arsinh}(2^{j-1})\), with distinctness and the stated circle-root hypothesis still required.
A nonzero polynomial of degree less than \(d\) cannot vanish at all \(d\) nodes.

<a id="dual"></a>
## Independent review of the finite and continuous linear programs

On 10 December 2026 at 23:43 UTC a reviewing agent acting for Yin independently checked the fixed real-variable section, its use of (1)–(4), and the arithmetic certificate.
The reviewer did not participate in the proof development or receive its derivation.
The scope of this finding is (5), the continuous optimizer, the explicit polynomial witness, and the earlier identities as used for those conclusions.

An even grid with \(n\ge2k\) has \(n/2\) distinct upper-semicircle traces and contains neither real endpoint.
Each symmetric \(2k\)-point subset selects precisely \(k\) traces.
At a zero of \(z^k H(z+z^{-1})\) the derivative has modulus \(|1-z^{-2}|\,|H'(x)|=2\sin\theta\,|H'(x)|\).
The two conjugates give equal contributions, so the resulting sum is exactly \(\sum v(x)/|H'(x)|\).
The padded expression (3) gives the same sum and introduces no scaling factor in passing to the linear program.

The upper and lower inequalities at a trace have nonnegative multipliers; subtracting them gives one signed weight with the required moments.
Since \(v(x)>0\), a dual minimum can take the positive and negative parts of the weight as its multipliers and pay exactly \(v(x)|b|\).
The evaluation constraints on any \(k\) distinct points bound every coefficient by invertibility of the Vandermonde matrix.
The zero primal polynomial and the interpolation weights on any such support give feasibility on both sides, and finite-dimensional linear programming duality gives equality and attainment.
For a minimum-support dual optimum, any dependence of the support columns allows a small variation in both directions without changing signs, so the objective has slope zero.
Continuing toward the first vanished weight reduces support.
For fewer than \(k\) support points one can multiply their vanishing product by a monomial to make it monic of degree \(k-1\), contradicting the moment functional, also for empty support when \(k=1\).
Thus an optimum has exactly \(k\) nonzero weights, uniquely \(1/H'(x_i)\) on its support by Lagrange interpolation.
Conversely every such support gives a feasible dual vector of precisely the subset cost.
This gives the claimed exact optimum even at \(n=d\), and equation (2) applies with its additional grid-size hypothesis for the approximation to the unrestricted node problem.

For the continuous constraints, \(z^{-k}(D-D^*)\) is antisymmetric under inversion and its outer coefficients are \(1-\delta\) and \(-(1-\delta)\).
Dividing \(z^j-z^{-j}\) by \(z-z^{-1}\) gives the monic degree-\((j-1)\) polynomial \(U_{j-1}(x/2)\).
Thus \(p_*\) is a real polynomial with leading coefficient \(K(1-\delta)=K-2/K\).
On the circle, \(|D^*|=|D|\), \(|z-z^{-1}|=2\sin\theta\) on the upper semicircle, and \(K|D|=w\), proving feasibility.
The minimizing set of (1) consists of conjugate pairs and has neither endpoint since \(d\) is even and \((D+D^*)(\pm1)=2D(\pm1)\ne0\).
Its \(k\) traces therefore bound the leading coefficient of every feasible polynomial by that same optimum.
Indeed equality forces its values at these traces to be \(v(x_i)\operatorname{sgn}(1/H'(x_i))\), which also determines the optimizer uniquely.

For \(u=g-f\ne0\), the coefficient of \(z^{k+\deg u}\) in \(z^k u(z+z^{-1})=G-F\) is \(\operatorname{lc}(u)\), including when \(u\) is a constant.
The Chebyshev factor in the proposed certificate is monic of degree \(k-1-\deg u\) and its product with \(\sin\theta\) has modulus at most one.
Together with \(|u|\le\sqrt2 w\), this gives a feasible polynomial for the maximization program, with leading coefficient of modulus \(|\operatorname{lc}(G-F)|/\sqrt2\).
Choosing its sign proves the claimed lower bound on the grid and the interval, consistent with \(2\sqrt2\sinh L\) in (1) and both constants of (4).

<a id="example"></a>
## Independent check of the degree-ten Lehmer certificate

On 10 December 2026 at 23:47 UTC a reviewing agent acting on behalf of Yin inspected the fixed Lehmer example and the minimum, linear-program and coefficient interfaces it uses.
The agent did not develop the example or its interpolation argument and received the fixed text without a proof summary or prior finding on this certificate.
This finding covers the example and the specific interfaces applied below.
The two rational bounds, both strict threshold comparisons and the exclusion of a square input are correct.

Expanding \(z^5 f(z+z^{-1})\) recovers the given degree-ten polynomial, and taking \(\operatorname{Res}_y(f(y),x+2-y^2)\) recovers the specified monic \(g\).
An exact Euclidean resultant computation gives \(\operatorname{Res}(f,g)=-32\), so the two circle weights never vanish simultaneously.
For a further check of the irreducible positive-measure hypothesis, modulo two \(f=x^5+x^4+x^3+x^2+1\) divides \(x^{32}-x\) and is nonzero at zero and one.
Every irreducible factor therefore has degree five, giving irreducibility over \(\mathbb Q\).
Sturm counting for \(f\) gives four roots in \((-2,2)\) and one in \((2,3)\), with no endpoint root.
In the totally real trace field the discriminant \(x^2-4\) is negative at a compact embedding, so adjoining a root of \(z^2-xz+1\) doubles the degree.
Thus \(F\) meets the Salem minimum hypotheses of the rate comparison.

For \(T=2500(f^2+g^2)-(4-x^2)P^2\), I recomputed the signed remainder sequence over \(\mathbb Q\) to a nonzero constant.
Its degrees run consecutively from ten to zero.
At \(-2\) the signs are \(+,-,+,-,+,-,-,-,-,-,-\); at two they are \(+,+,+,+,+,+,-,+,-,+,-\).
The equal variation counts of five exclude roots on the interval, and \(T(0)=9624\) gives its positive sign.
Consequently \(\sin^2\theta\,(P/25)^2\le f^2+g^2\), since \(\sin^2\theta=(4-x^2)/4\).
The continuous program in degree \(k=5\) maximizes the quartic leading coefficient, so this certificate gives its lower bound \(54/25\).

For each of the five rational intervals I counted exactly one real zero of \(C_8\) by Sturm's theorem.
The numbers of roots strictly between their upper endpoints and two are respectively \(0,2,4,5,6\).
Since \(2\cos(m\pi/16)\) decreases with odd \(m=1,3,\ldots,15\), these ranks verify the claimed identifications \(m=1,5,9,11,13\).
The endpoint signs in their displayed order are \((-,+),(-,+),(-,+),(+,-),(-,+)\).
For a second exact check on the arithmetic, let \(r_I\) be \(10^4(F_I^2+G_I^2)\) divided by \(t^2(1-M_I^2/4)h_I^2\), in the notation of the certificate.
Using rational interval Horner multiplication with the two endpoints at every step, I obtained the integers \(\lfloor1000r_I\rfloor=975,988,980,976,906\), respectively.
Every \(r_I<1\).
The five zeros supply ten distinct conjugation-symmetric nodes on the negative sixteenth-power grid, and \(h_I\) bounds \(|H'(x)|\) below by separation from each of the other intervals.
Their cost is therefore strictly less than \((60+55+89+44+12)/100=13/5\).
The continuous minimum is at most that cost.

The minimum formula gives \(K-2/K=2\sqrt2\,\sinh L\).
At \(L=\log2\) the right side equals \(3/\sqrt2<54/25\), while at \(L=\operatorname{arsinh}(1)\) it equals \(2\sqrt2>13/5\).
Monotonicity gives precisely \(\log2<L<\operatorname{arsinh}(1)\).
The earlier rate floor \(L\ge j\log2\) is compatible with \(j=1\) on these numerical data, while the coefficient-based floor for a square would require \(L\ge\operatorname{arsinh}(1)\).
Also \(g-f\) has leading term \(-2x^4\), so \(z^5(g-f)(z+z^{-1})\) has leading coefficient \(-2\).
The necessary divisibility by \(2^{j+1}=4\) fails directly.
Both exclusions apply to this individual input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Linear-program finding](#dual) | independently reviewed |
| [Lehmer example](#example) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [The exact minimum](../../claims/Yin_C_G0147_v72.md#minimum) | Spectral factor, residue signs, attainment and uniqueness without a reality constraint, conjugation, the weighted phase-loss bound and the rate normalization. |
| [Finding](#finding) | [Dyadic rounding](../../claims/Yin_C_G0147_v72.md#grid) | Radial contraction, angular derivative, separation, simultaneous chord distortion, conjugate ties and uniform additive error. |
| [Finding](#finding) | [Padded test](../../claims/Yin_C_G0147_v72.md#padding) | Derivative identity, two separate companion infima, equivalence to bounded rate and the conditional interval criterion. |
| [Finding](#finding) | [Coefficient digit](../../claims/Yin_C_G0147_v72.md#digit) | Lagrange leading coefficient, absolute residues, both constants in (4), dyadic divisibility and partial node collisions. |
| [Finding](#finding) | [Limiting norm](../../claims/Yin_C_G0147_v58.md#limit) | Exact identification of \(L\) and the deep full-power lower bound. |
| [Finding](#finding) | [Invariant metrics](../../claims/Yin_C_G0147_v63.md#metric) | Residues and optimized rank-one norm, including vanishing update coordinates and the extension to simple arbitrary nodes. |
| [Finding](#finding) | [Fixed interval](../../claims/Yin_C_G0147_v62.md#depth) | Construction of actual degree-preserving \(2^j\)-th powers in the fixed measure interval if the gap fails. |
| [Finding](#finding) | [Full-power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise modulus at the two dyadic powers including when the top coefficient differences vanish. |
| [Linear-program finding](#dual) | [Finite and continuous programs](../../claims/Yin_C_G0147_v72.md#linear) | Exact symmetric-grid linear program and dual, support size, continuous optimizer and arithmetic certificate. |
| [Linear-program finding](#dual) | [Unrestricted optimizer](../../claims/Yin_C_G0147_v72.md#minimum) | Spectral factor, exact minimum and the symmetric minimizing set used by the continuous constraints. |
| [Linear-program finding](#dual) | [Prescribed grid](../../claims/Yin_C_G0147_v72.md#grid) | Range in which the symmetric-grid optimum approximates the continuous cost. |
| [Linear-program finding](#dual) | [Padded grid value](../../claims/Yin_C_G0147_v72.md#padding) | Equality of (3) with the cost on the selected nodes. |
| [Linear-program finding](#dual) | [First differing coefficient](../../claims/Yin_C_G0147_v72.md#digit) | Explicit feasible-polynomial realization of both constants of (4). |
| [Lehmer example](#example) | [Lehmer certificate](../../claims/Yin_C_G0147_v72.md#lehmer) | Both trace polynomials, the Sturm signs, five exact rational interval bounds, the two thresholds and the direct divisibility exclusion. |
| [Lehmer example](#example) | [Continuous minimum](../../claims/Yin_C_G0147_v72.md#minimum) | Applicability to the coprime reciprocal pair and the conversion between the minimum cost and \(L\). |
| [Lehmer example](#example) | [Linear optimization](../../claims/Yin_C_G0147_v72.md#linear) | The feasible quartic lower bound and the cost of the specific symmetric set as an upper bound. |
| [Lehmer example](#example) | [Coefficient floor](../../claims/Yin_C_G0147_v72.md#digit) | The numerical threshold at \(j=1\) and the leading coefficient of \(G-F\). |
| [Lehmer example](#example) | [Earlier rate floor](../../claims/Yin_C_G0147_v58.md#limit) | The fixed-input lower bound \(L\ge j\log2\) at a degree-preserving full power. |
| [Lehmer example](#example) | [Power coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | The necessary modulus four for the two adjacent powered polynomials when the first is a full square. |
