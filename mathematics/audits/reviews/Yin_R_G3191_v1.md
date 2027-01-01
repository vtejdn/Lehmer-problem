---
author: Yin
---

# Independent review of the pole areas and degree ratios in C1022 v4

## Finding

At 2027-01-01T05:47 UTC I found no mathematical gap in the full statement and argument of [C1022 v4](../../claims/Yin_C_G1022_v4.md#statement).
I checked the entire working file `mathematics/claims/Yin_C_G1022_v4.md` with SHA-256 `7C69B9CA371F46D51166CDF888EBACFEFC2263D882ACB26E84F17416F7ACB18C`.
For every list in (1) and every numerator in the statement, the full lift satisfies \(\mu>n/(2t(t+2))\ge1\).
The bound (5) holds whenever the orders include \(2,3\).
The two specified choices of numerator give monic lifts for every list in (1), including the examples for every integer \(k\ge2\).

I conducted this initial independent review for Sheng Yin as a separately assigned Codex agent in an isolated context with no role in proof development.
I formed my findings from the fixed candidate, the cited mathematical arguments and the relevant source statements with prior assessments withheld.
I then compared the input decisions, their selected reviews and the recorded source evidence at the interfaces used below.
This finding concerns the intermediate claim and gives no Task verdict.

### The actual denominator and the construction

Writing \(N=\prod_i a_i\), the reciprocal equation gives \(N/n=\sum_i N/a_i-N\).
This integer divides \(N\) and is a unit modulo each \(a_i\), hence equals one.
There must be at least three orders, and the only possible distinct triple below product \(30\) is \(2,3,4\), which fails coprimality.
Thus \(n\ge30\cdot2^{t-3}\).
In (4) the residues of the successive orders modulo each earlier order are \(1\) through step \(k\) and \(-1\) at the last step.
The telescoping sum through step \(k\) is \(1-1/N_k\), and adding \(1/(N_k-1)\) gives the claimed excess \(1/n\).
I get \(N_2=6,N_3=42\) and final products \(30,1722\).

The nontrivial root sets are disjoint since their orders divide pairwise coprime integers.
The simple factor \(X-1\) contributes one to both degrees, giving \(\deg S=1+\sum_i(a_i-1)\) and \(\deg B=1+tn-n\sum_i1/a_i=n(t-1)\).
These are actual finite poles because the resultant excludes cancellation.
In (4) their number grows at least as \(t+1\).
At \(-1\) the order \(n/2\) forces at least \(n/2+1\) terms since the operators \((X\,d/dX)^i\) for \(0\le i<v\) evaluated there give an invertible Vandermonde matrix on the signed coefficients of a polynomial with \(v\) terms.

Multiplication of \(B'/(nB)\) by \(S\) gives (6) because the coefficient of \(1/(X-1)\) after expanding the logarithmic derivatives is \(1/n-\sum_i1/a_i=-1\).
This proves integrality and gives \(U(1)=1\).
At \(r\ne1\) with \(r^{a_i}=1\), just the \(i\)-th summand survives.
For \(j\ne i\), an inverse exponent \(b\) modulo \(a_i\) gives \(Q_{a_j}(r)Q_b(r^{a_j})=1\).
The map \(r\mapsto r^{a_j}\) permutes the entire nontrivial root set, including roots of proper divisor order, so its numerator and denominator products in (7) cancel.
Taking absolute products of \(U(r)\) with the actual multiplicities \(n/a_i\) gives the unit resultant in (2).

### Elimination and simultaneous inverses

I checked the inputs to C1022 v3 with \(a=\deg A\), \(b=\deg B\), \(n=a-b\), \(G=B/S=\gcd(B,B')\), \(c=\operatorname{cont}W\) and \(H=W/c\).
For a general monic integral pair as in (8), the monic rational factors \(G,S\) are integral by the primitive product calculation over \(\mathbb Z\).
The leading term of \(A'S-A(B'/G)\) is \(nX^{a+\deg S-1}\), and at a finite pole \(W(r)=-m_rA(r)S'(r)\ne0\).
Away from the poles \(f'=GW/B^2\), so \(H\) counts every finite critical point with multiplicity equal to its local degree minus one.

The multiplication determinant modulo a monic polynomial is the root product even with repetitions, by triangularity in the successive product basis of v3.
The unit resultant gives integral multiplication inverses modulo \(A\) and \(B\).
Modulo each prime the primitive \(H\) stays nonzero, and any root of its reduction is algebraic over the constant field.
A common root with \(A-YB\) would annihilate both \(A\) and \(B\) by transcendence of \(Y\), contradicting the inverses.
Thus the determinant for \(H\) is primitive even if its degree drops upon reduction, and replacing \(H\) by \(W\) contributes exactly \(c^a\) to the content.
Reversing the resultant gives degree \(h\) in \(Y\) and absolute leading coefficient
\[
 L=(n/c)^a\prod_{H(\xi)=0}|B(\xi)|=(n/c)^n|\operatorname{Res}(H,B)|.
\]
The lift has both end coefficients \(L\ge1\) and a quadratic \(z^2-f(\xi)z+1\) for each occurrence of \(\xi\).
Each pair contributes \(\rho(f(\xi))\ge0\), including zero for the double roots at the endpoints.
The full measure includes \(\log L\), so every finite critical height is at most \(\mu\) for all the allowed numerators.

For \(L=1\) the factors in the formula force \(c=n\) and a unit resultant for \(H,B\).
The multiplication inverses survive reduction modulo every \(n>1\), including composite \(n\).
The identity \(A'B-AB'=nGH\) gives \(A'=0\) modulo \((n,A)\) and \(B'=0\) modulo \((n,B)\) after the respective cancellations.
Monic division gives coefficientwise divisibility by \(n\) since the derivatives have smaller degrees than their respective moduli.
For \(n=1\) the divisibility is immediate.
Monic division and \(H(r)=-A(r)U(r)\) give the necessity in v3 (4).
For \(A=X^nB\pm1\), the values at finite poles are \(\pm1\), and direct cancellation gives \(W/n=X^{n-1}BS\mp U\).
It is monic integral and has values \(\mp U(r)\) at the poles, proving \(c=n\) and \(L=1\) for both signs.

At parameter \(1/w=0\) the derivative \(F_V\) of the defining polynomial in v3 equals \(n\) at the chosen root at infinity and \(-m_r\kappa_r^{m_r-1}B_r(r)\ne0\) at the chosen root for \(r\).
Here \(\kappa_r^{m_r}=A(r)/B_r(r)\).
The separating circle has a positive minimum modulus for the original polynomial, and nearby perturbations are uniformly smaller there.
The disk comparison preserves count one, and integrating \(VF_V/F\) around the circle with factor \(1/(2\pi i)\) gives that root holomorphically.
For nonzero parameters in the disk the degree stays \(a\), and a repeated root would have critical height \(e_p\log|w|>\mu\).
A finite subdivision of each radial segment still works for nearby endpoints, with the same matching roots near the joins.
This verifies the holomorphic continuation even though other roots may degenerate at zero.

For a common multiple \(N\) of the pole orders the rotations in v3 (6) give \(\sum_p e_p=n+b=a\) entries above \(u^N+u^{-N}\).
Their first terms separate them near infinity, and any meeting persists locally by simplicity and hence throughout the connected exterior.
Equality of two images forces equality of the exterior quadratic roots \(w^{e_p}\) and \((w')^{e_{p'}}\).
Choosing a single \(N\)-th root of that value forces the same entry, proving injectivity and disjointness simultaneously for unequal pole orders.
The derivative of \(w^{e_p}+w^{-e_p}\) is nonzero on each exterior, giving regularity there.

### The two area estimates

For \(s>\mu\) all circles of radii \(R_p=\exp(s/e_p)\) are strictly inside the domains of the exterior maps.
At a finite pole the disk map in \(u=1/w\) extends injectively across zero because only the center maps to the pole.
The centers stay outside every other image.
Integrating the squared derivative over the disk of radius \(R_r^{-1}\) eliminates mixed terms and gives the weight \(2j^2\int_0^{R_r^{-1}}v^{2j-1}\,dv=jR_r^{-2j}\) after division by \(\pi\).
The \(j=1\) term is exactly the lower bound in (9).

The simple pole of \(x_\infty\) at infinity makes the complement \(K_s\) bounded.
Injectivity on the closed exterior and on a collar of its circle identifies the sole boundary, with the bounded side on the left as the angle increases.
The integral of \(\overline X\,dX/(2i)\) reduces to \(\int x\,dy\), which counts horizontal intervals by their right endpoints minus their left endpoints.
The analytic height has only finitely many stationary points since it is nonconstant.
The leading Laurent coefficient one gives \(R_\infty^2\) in the normalized area, the translation contributes zero and frequency \(-j\) gives \(-j|c_j|^2R_\infty^{-2j}\).
This checks (10) directly with the identity weight in the v1 calculation.
Uniform convergence of the series and derivatives holds on the chosen circles.
All the finite images fit disjointly in this one complement, so division by \(e^{2s/n}\) adds \(1/n\) to \(1/m_r\) in the exponent in (8).
Only the finite sum of first terms passes to \(s\downarrow\mu\), which also covers \(\mu=0\).

### Products for every numerator

For \(d=a_i\) put \(M=n/d\).
Each \(\prod_{Q_d(r)=0}|A(r)|=|\operatorname{Res}(Q_d,A)|\) is a positive integer.
Their powers \(M\), together with \(|A(1)|\), multiply to one, so every group product is one.
This argument permits individual moduli different from one within a group.

For order two all other orders are odd, and \(|B_{-1}(-1)|=2\).
At order three conjugacy gives \(|A(r)|=1\) at both roots, and every other \(Q_{a_j}(r)\) has modulus one since \(r^{a_j}\) equals \(r\) or \(\bar r\).
Thus \(|B_r(r)|=3^{(1+n/3)/2}\) there.
The three contributions are \(2^{-4/n}e^{-6\mu/n}\) and twice \(3^{-1-3/n}e^{-8\mu/n}\).
Using \(16\le27\) and \(\mu\ge0\) gives the common lower bound for their sum in the candidate and yields (5) after taking logarithms.
The sum tends to \(5/3\) if \(n\to\infty\) and \(\mu=o(n)\).

In general the single factor \(X-1\) contributes \(d^{1/M}\) to \(\prod |B_r(r)|^{1/M}\).
The \(M\) copies of the vanishing factor contribute \(\prod |Q_d'(r)|=d^{d-1}/d=d^{d-2}\), and every other group contributes one by (7).
This verifies the exponent \(d-2+d/n\) for the actual denominator.
Dividing the \(d-1\) positive terms by their geometric mean makes the sum of their logarithms zero.
Applying \(\log x\le x-1\) to these ratios bounds the group sum in (8) from below by
\[
 (d-1)d^{-2(d-2+d/n)/(d-1)}e^{-2(d+1)\mu/n}
 =d^{-1}e^{g_d-2(d+1)\mu/n}.
\]
All groups enter (8) together, and dropping the positive term at \(1\) preserves the needed inequality.

For \(d=2\), \(g_2=(1-4/n)\log2\ge26/45>1/2\).
For \(d\ge3\), at least two other coprime orders give \(M\ge6\).
The bounds \(\log d\ge2(d-1)/(d+1)\) and \(\log(1-1/d)\ge-1/(d-1)\) give
\[
 g_d-1/d\ge\frac{(d-3)(4d-1)}{3d(d-1)(d+1)}\ge0.
\]
The first logarithmic bound follows from the nonnegative derivative of the difference in v4 and the second from \(\log(1+x)\le x\).
The linear bound for the exponential works for either sign of its argument.
With \(q=1+1/n\), the sum of \((d+1)/d\) is \(t+q\), so
\[
 2(t+q)\mu/n\ge q-1+\sum_d d^{-2}\ge 1/n+q^2/t>1/t.
\]
Since \(q<2\), the first inequality of (3) is strict.
At \(t=3\) the minimum product bound is \(30=2t(t+2)\), and doubling it at each step suffices because \(2t(t+2)-(t+1)(t+3)=t^2-3>0\).

### The boundary case and scope

With one order equal to one, the remaining reciprocals sum to \(1/n\) and each is at least \(1/n\), forcing precisely the pair \(1,n\), including \(1,1\).
Then \(Q_1=1\), \(B=X^n-1\), \(G=1\) and \(k=1\).
For \(A=B^2+1\) we have \(A(r)=1\) at every finite pole \(r\).
The polynomial \(W/n=X^{n-1}(B^2-1)=X^{2n-1}(X^n-2)\) is monic and takes values of modulus one at all these poles.
The leading coefficient is one, and the critical values \(-2,2\) occur with multiplicities \(2n-1,n\), respectively.
Thus \(P=(z+1)^{4n-2}(z-1)^{2n}\) and \(\mu=0\), including \(n=1\).
This example concerns the enlarged family.
For the lists in (1) the estimates concern total natural logarithmic measure with all multiplicities and the leading coefficient.
Individual factors, other denominators and the unrestricted Lehmer problem remain outside the conclusion.

### Input decisions and source evidence

The [v3 decision](../../claims/Yin_C_G1022_v3.md#decision-critical-values-at-all-poles) selects [R3178](Yin_R_G3178_v1.md#finding) and [R3179](Yin_R_G3179_v1.md#finding) for the elimination, denominator criterion and simultaneous inverses checked above.
I also compared the [v1 decision](../../claims/Yin_C_G1022_v1.md#decision-critical-values) and [R3152](Yin_R_G3152_v1.md#finding) and [R3153](Yin_R_G3153_v1.md#finding) at the determinant, inverse and boundary calculations.
For the local contour integral I checked the [C1020 v4 decision](../../claims/Yin_C_G1020_v4.md#decision-conjugate-angles) and the corresponding passages of [R3132](Yin_R_G3132_v1.md#finding) and [R3136](Yin_R_G3136_v1.md#finding).
In each pair the reviewed hash matches the current mathematical text through its final newline before the assessment material.
I used these checks to establish the scope of prior coverage.
The area bound here uses the inverse maps directly and is independent of the logarithmic area estimate and the degree-dependent lower bound in v3.

I found the local source evidence sufficient at the indicated passages and accepted those inputs at their recorded scopes.
The JT26 audit makes the resultant normalization explicit, and Den09 supplies the normalized integral.
The root sum is derived in the Den09 audit from centered Jensen in Hay59.
Here \(P(0)=L\ne0\), so the interior corrections cancel the negative logarithms of root moduli and the boundary zeros have integrable logarithms and zero correction.
The recorded display issues in Hay59 leave the centered formula and the directly computed area weights above intact.
The Hun74 primitive product statement applies over \(\mathbb Z\), and the Sha23 comparison applies to polynomials holomorphic near the closed separating disk with strict inequality on its boundary.
I used the cited local source inspections without reopening the original publications or independently auditing their full proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v4 context](../../claims/Yin_C_G1022_v4.md#origin) | I checked how the ratio and the proposed area comparison relate to v3. |
| [Finding](#finding) | [C1022 v4 statement](../../claims/Yin_C_G1022_v4.md#statement) | I checked (1) through (5), the quantifiers on the orders and numerators, the lift and its total measure. |
| [Finding](#finding) | [Orders and shared root](../../claims/Yin_C_G1022_v4.md#orders) | I checked the recursion, pole and term counts, logarithmic derivative, unit products and both signs of the numerator. |
| [Finding](#finding) | [Areas](../../claims/Yin_C_G1022_v4.md#area) | I checked (8) through (10) for every monic pair under the stated degree and resultant hypotheses. |
| [Finding](#finding) | [Three poles](../../claims/Yin_C_G1022_v4.md#three) | I checked the group products, the three local constants, the exponential comparison and the limit. |
| [Finding](#finding) | [All pole groups](../../claims/Yin_C_G1022_v4.md#products) | I checked (11), the simultaneous lower bounds in (12), both ranges of the logarithmic estimate and strictness in (3). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G1022_v4.md#scope) | I checked the classification when an order is one, the full lift of measure zero and the limits of the exclusion. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the degree difference, pole orders, leading coefficient in (1) and prescribed denominator criterion (4). |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the determinant and its content, ramification multiplicities, leading coefficient and bound on every finite critical height. |
| [Finding](#finding) | [C1022 v3 denominator](../../claims/Yin_C_G1022_v3.md#denominator) | I checked both directions of the arithmetic criterion and the substitution for the two signs in v4. |
| [Finding](#finding) | [C1022 v3 branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked the local parameters, continuation, common fiber in (6), injectivity, regularity and disjointness. |
| [Finding](#finding) | [C1022 v1 content](../../claims/Yin_C_G1022_v1.md#content) | I compared the earlier determinant argument with the reduction of the monic quotient in v3. |
| [Finding](#finding) | [C1022 v1 inverse](../../claims/Yin_C_G1022_v1.md#branch) | I checked how radial continuation extends to a selected simple root at the initial parameter in v3. |
| [Finding](#finding) | [C1022 v1 area](../../claims/Yin_C_G1022_v1.md#area) | I checked the use of (8) with the identity polynomial and the orientation and Fourier weights for the exterior map in v4. |
| [Finding](#finding) | [C1020 v4 contour integral](../../claims/Yin_C_G1020_v4.md#motion) | I checked the simple root integral and local holomorphic dependence used in v3. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the root product and multiplicities for the convention recorded for arXiv v1, §2. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and all unit circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses and signs of the TIFR centered formula (1.2) in Part I, §1.2, pages 3–4. |
| [Finding](#finding) | [Hay59 area](../literature/Hay59/readme.md#area) | I compared the weights and display qualifications in TIFR Part III, §3.1, Lemma 1 and its application on pages 74–77. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the application of Lemma III.6.11, pages 162–163, to the monic rational factors of the denominator in v3. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict disk comparison and count with multiplicity in Corollary 7.44, pages 83–84, of the May 2023 notes. |
