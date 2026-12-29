---
author: Yin
---

# Independent review of the height bound at a prescribed order of contact

<a id="finding"></a>
## The comparison for distinct algebraic targets

At 2026-12-29T11:17 UTC I found both estimates (1) and (2) of [C975 v4](../../claims/Yin_C_G0975_v4.md#statement) proved as stated.
I reviewed the entire argument for Sheng Yin in an isolated agent context with no role in its development.
The file before assessment had SHA-256 digest 12AD280D08B21DE23A9D373776BA7073F7BE8B517C312E0EABA876CAD98D4F7E.
I reported my initial findings from that text and its mathematical inputs before consulting source records, assessments or prior reviews of the inputs.
I received no development discussion, drafts or author defenses.

The constants are absolute for all number fields, all linearly independent pairs with \(U(0)=1\) and all lists of \(n\ge2\) distinct nonzero targets satisfying \(P_i(0)\ne0\) and the smallness condition on \(\tau\).
For (1) the stated restrictions on \(A,B,J,\Lambda,L\) and \(l\lambda\) suffice simultaneously for every \(0<s\le\min(1/b,1/J)\).
The result concerns complete fibers and gives no conclusion about a chosen factor or completion of a Task.

### Normalization and the two product estimates

Independence gives a finite first order \(b\) and a nonzero minor \(\Delta\).
The constant term of \(U\) bounds every \(C_v\) below by one and every embedded mean of \(\log g_\sigma\) below by zero.
Dividing out the greatest common divisor leaves a strictly positive maximum on each circle.
The removed factor contributes a continuous nonincreasing logarithmic mean in the depth variable by the root formula.
For the remaining pair the phase average of \(\log|U-\xi V|\) equals the log maximum.
The bounded positive part and finite integral of that maximum's logarithm allow interchange of the two circular integrals, giving monotonicity.
This proves the bound by \(H(0)\) even when a circle passes through a common zero.

The Gauss norm and the circle mean at depth zero count all roots with their multiplicities after the leading coefficient cancels by the product formula.
They give zero in total for a constant fiber, so a drop in degree causes no correction.
At positive depth only the complex mean of \(\log|P_i|\) can decrease in this calculation.
This gives (3) with the stated sign and equality at zero.
The exceptional angles from polynomial zeros have measure zero, and all relevant logarithms there are locally integrable.

For the ordered pair sum each target norm occurs \(2(n-1)\) times, and the squared product of the differences is in \(K^\times\).
The total energy is therefore \(2(n-1)\sum_i h(y_i)\) with the stated weights, counting a conjugate pair of complex embeddings twice.
The finite determinant inequality works in the Gauss field.
At infinity the circle argument in C975 v1 uses distinctness to get \(d_{k+1}>0\) and uses the Vandermonde bound to make the majorant nonnegative.
For the zero-mass reduction one can choose a chart whose point at infinity lies outside the union of the circles.
In that chart the measures have bounded densities on the circles and finite logarithmic energy.
Neither local argument needs the points to be conjugate.
Ties ordered by index give measurable sets of exactly \(k\) indices.

Since \(\log(2/\tau)\le\log(2n)\), one has \(n\lambda\ge\sqrt n\) and hence \(\lambda\le k/n\le2\lambda<1\) for sufficiently small \(\tau\).
After division by \(n\) the weighted sum of the positive parts of the retained sums is \(O(\tau/\lambda)\).
For the full product the upper bound on the positive part of the log sum divided by \(n\) is
\[
 O\left(\frac{\tau}{\lambda}+\lambda\log(1/\tau)+\frac1n+(1+\lambda)\sqrt{\tau}\right)
 =O(\epsilon).
\]
This bounds the negative contribution of the full sum of \(\mathcal L_i\) and gives (4) at zero.

Replacing the first row by \(P_i\) preserves the minor, while replacing the second row by \(P_i\) gives \(-y_i\Delta\).
Together these identities give \(\max(1,|y_i|_v)|\Delta|_v\le C_v\|P_i\|_v\).
At infinity Jensen after removing \(z^b\) gives the lower bound \(\log|\sigma\Delta|-bs\).
The constant terms have maximum at most the exponential of the mean log maximum, so the upper bound is twice this mean plus \(\log 2\).
The product formula now gives (5), and the exceptional finite contribution costs at most \((k/n)(2H(s)+\log 2+bs)\).

### Averaging the derivatives

The means of the two initial logarithms are controlled in different ways.
The first is zero since \(U(0)=1\), while \(|P_i(0)|_v\le C_v\max(1,|y_i|_v)\) controls the negative of the second after averaging over embeddings.
Consequently the mean of \(B_{\sigma i}\) is \(O(1+H_*)\) even if an individual complex constant is very small.
At a common zero-free boundary of depth \(t\in[s/4,s/3]\), Jensen bounds both the absolute boundary logarithm integral and the total interior depth by \(B_{\sigma i}\).
Common zeros can be counted in both rows before canceling.

On the strip in the proof, \(u=e^{t-x}\) satisfies \(u\ge e^{-1}\) and \(1-u\asymp s\).
The differentiated Poisson kernel has angular mean modulus \(2u/(1-u^2)\), whose integral in \(x\) is bounded.
For a disk factor of scaled zero \(\alpha\), the reciprocal product of distances has bounded integral on the strip.
Indeed for \(|\alpha|\ge1/4\) the angular tail beyond \(s\) costs \(O(s\int_s^\pi \theta^{-2}\,d\theta)\) after rotation.
On the remaining rectangle one distance is at least a constant times \(s\) and the integral of the reciprocal of the other is \(O(s)\).
For smaller \(|\alpha|\) both distances are bounded below.
The numerator \(u(1-|\alpha|^2)\) thus charges at most a constant times the interior depth.

Each zero close enough to affect the tail of \(s/r_i\) for \(u'>16\) has depth at least \(5s/12\) relative to the chosen boundary and covers angles of measure \(O(s/u')\) modulo one period.
Each strip point contributes to \(T_i\) for angles of measure \(O(s)\), canceling its factor \(1/s\).
The disks of radius \(r_i\) about points within \(r_i\) of the center avoid poles and lie in the disk of radius \(s/4\).
The area mean bound there and Cauchy's estimate on the shrinking disks cost at most \(J^{-1}(l/r_i+CsT_i/r_i^2)\) per step.
This proves the pointwise derivative bound including \(j=0\).
Integrating \(\min(\beta,Ae^{-v})\) for \(A\ge1\) gives \(\beta(1+\log(A/\beta))\), so (6) holds for every measurable event of probability \(0<\beta\le1\) without any independence requirement.

### Contact, exceptional indices and iteration

Each Euler derivative raises the denominator power of \(U\) by at most one.
The operator kills both \(A\) and \(B\), and the initial coefficient of \(W\) is the contact coefficient multiplied by \(l\) real factors in \([1/L,1]\).
The finite estimate applies to the contact coefficient before these factors are introduced.
The product formula therefore loses at most \(\gamma+\gamma_0\), the real factors cost at most \(l\log L\), and Jensen costs \(Js\), proving (7).
For each term \(a_m z^m\) of \(A\), moving \(z^m\) through the operator leaves factors \(J^{-1}\partial+(m-j)/J\) with \(|m-j|\le J\).
Their expansion costs at most \(2^l\), and there are at most \(l\le L\) terms with \(|a_m z^m|\le M_\sigma\).
The remaining power of \(U\) is \(l\) after inserting \(Z_i=P_i/U\).
The target normalization leaves \(\max(1,|y_i|)/|y_i|\), giving precisely the inverse-target term in (8).

In the bound for \(\mathbb E X\) the finite contributions combine to \(-l\gamma\) after including \(H_0\) and \((l+1)H(s)\).
The bound on \(X_-\) uses (6) on the full space and \(h(1/y_i)=h(y_i)\).
Since \(X_+\) depends only on the embedding and angle, the conditional fraction \(k/n\) multiplies its entire mean, including the single \(H_0\) term.
Applying (6) on the exceptional set separately gives (9), using \(\epsilon=\lambda\log(2/\tau)\ll\lambda\log(2/\lambda)\).

Every depth \(s/4^j\) satisfies the original two depth constraints.
With \(q=C_3l\lambda\le1/2\), the remainder is bounded by \(q^j H(0)\) for each fixed input.
The coefficient of \(M\) sums to \(1+O(q)\), and \(\sum_{j\ge0}jq^j=q/(1-q)^2\) controls the added logarithms uniformly.
This yields (1).
For \(A=1,\ B=V(0)\), including \(B=0\), the support union is \(\{0\}\), \(J=b\), and \(H_0\le H(1/b)\) by the constant terms.
Absorbing \(C\lambda H(1/b)\) gives (2) with the stated additive and multiplicative errors.

### Sources and limits

I checked the cited height conventions and the centered Jensen formula against the recorded source inspections, including the boundary-zero qualification in Hay59.
I accept those inputs at that scope.
The [source check for the Vandermonde bound](Yin_R_G2643_v1.md#finding) identifies Mahler's Theorem 1 for complex polynomials, and the [inspection of CGHR23](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) identifies the differentiated Poisson–Jensen method in §4, pp. 154–155.
The uniform constants here follow from the local estimates.
I found no missing source premise for these uses.
I did not reopen the original publications, re-audit their proofs or review unrelated results of the cited Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Comparison](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Comparison](#finding) | [C975 v4 statement](../../claims/Yin_C_G0975_v4.md#statement) | All quantifiers, common factors, radial means, (1) and the specialization to (2). |
| [Comparison](#finding) | [C975 v4 places](../../claims/Yin_C_G0975_v4.md#places) | Local identities, arbitrary lists, both product estimates, fixed deletion count and (3)–(5). |
| [Comparison](#finding) | [C975 v4 derivatives](../../claims/Yin_C_G0975_v4.md#derivatives) | Constants over embeddings, annulus, disks and every event in (6). |
| [Comparison](#finding) | [C975 v4 operator](../../claims/Yin_C_G0975_v4.md#operator) | Polynomiality, first coefficient, both substitutions, finite and infinite costs in (7)–(8). |
| [Comparison](#finding) | [C975 v4 iteration](../../claims/Yin_C_G0975_v4.md#iteration) | Conditional proportion, (9), uniform constants, convergence and scope. |
| [Comparison](#finding) | [Absolute height](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, p. 4, local absolute values and weights over any containing field. |
| [Comparison](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, (1.2), centered formula after removing initial powers and treatment of boundary zeros. |
| [Comparison](#finding) | [C975 v1 statement](../../claims/Yin_C_G0975_v1.md#statement) | Projective normalization, targets in valued extensions and the role of the relative orbit. |
| [Comparison](#finding) | [C975 v1 discriminant](../../claims/Yin_C_G0975_v1.md#discriminant) | Ordered pairs, finite estimate (3) and Vandermonde lower bound with arbitrary distinct points. |
| [Comparison](#finding) | [C975 v1 energy](../../claims/Yin_C_G0975_v1.md#energy) | Circle regularization, signed energy, positive part and local (7) for a list. |
| [Comparison](#finding) | [C975 v1 upper bound](../../claims/Yin_C_G0975_v1.md#upper) | Full product (8), parameter choice and direction of the estimate at zero. |
| [Comparison](#finding) | [C975 v2 heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2) for actual degrees, constants and multiplicities over a splitting field. |
| [Comparison](#finding) | [C975 v3 statement](../../claims/Yin_C_G0975_v3.md#statement) | Joint height at variable radius and projective coefficient height only. |
| [Comparison](#finding) | [C345 v993 means](../../claims/Yin_C_G0345_v993.md#common) | Phase integral and radial monotonicity after extracting common factors. |
| [Comparison](#finding) | [C345 v993 annulus](../../claims/Yin_C_G0345_v993.md#annulus) | Boundary data, kernel and disk factors in (9)–(10) before summing over indices. |
| [Comparison](#finding) | [C345 v993 disks](../../claims/Yin_C_G0345_v993.md#circle) | Lifts, area averages and derivative bounds in (11)–(12) for one index. |
| [Comparison](#finding) | [C345 v995 statement](../../claims/Yin_C_G0345_v995.md#statement) | Comparison with the original algebraic unit and its full list of conjugates. |
| [Comparison](#finding) | [C345 v995 product space](../../claims/Yin_C_G0345_v995.md#local) | Event bound (10) with the new average over embeddings and targets. |
| [Comparison](#finding) | [C345 v995 contact](../../claims/Yin_C_G0345_v995.md#contact) | Comparison of the index-independent term and the iteration in (12)–(14). |
| [Comparison](#finding) | [C345 v995 operator](../../claims/Yin_C_G0345_v995.md#threshold) | Support annihilation, leading term and expansion after moving a monomial outside. |
| [Comparison](#finding) | [C904 v290 minor](../../claims/Yin_C_G0904_v290.md#minor) | First nonzero minor argument in (10), adapted to both row replacements. |
| [Comparison](#finding) | [Signed energy](../../claims/Yin_C_G0345_v172.md#disk) | Nonnegativity on compactly supported signed measures of zero mass and finite energy in C975 v1. |
| [Comparison](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicities, constants and invariance under field extension in C975 v2. |
| [Comparison](#finding) | [R2643](Yin_R_G2643_v1.md#finding) | Prior source inspection of Mahler's Theorem 1 and its use for the complex Vandermonde bound. |
| [Comparison](#finding) | [R1610](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | Recorded source attribution for the differentiated Poisson–Jensen method only. |
