---
author: Yin
---

# Critical values of rational functions with unit resultant and several poles

## Finding

At 2027-01-01T05:26 UTC I found no mathematical gap in the statement or complete argument of Yin_C_G1022_v3.
I reviewed the working file with SHA-256 `099A8ED77B04233149F8773186913E6CDA536F71D35CE0340DB810308E1526E0`.
The hash covers the whole file and this finding covers the mathematics through the section on scope.

I performed this initial independent review as an isolated Codex agent for Sheng Yin with no role in developing the proof.
I read the candidate and the cited mathematical passages of C1022 v1 and v2 and C1020 v4 with assessments withheld.
I formed my first findings before consulting the relevant input decisions or source audits.
I then checked the selected decisions in those three versions and read the cited source passages in the local audits.
I used no earlier project review verdict, proposer discussion or defense.
The earlier polynomial and root motion arguments supply context for calculations repeated in v3.

### Elimination and the denominator

Gauss's lemma applies to the primitive integral multiples of the monic rational factors \(G,S\) of \(B\).
Their product is primitive, so its leading coefficient, which is also its content as a positive multiple of \(B\), is one.
The value \(W(r)=-m_rA(r)S'(r)\) is nonzero at every finite pole.
Off the poles \(G/B^2\) is nonvanishing, so the order of \(H\) at each finite critical point equals the local degree minus one.
The leading terms in \(A'S-A(B'/G)\) give degree \(a+\ell-1\) and coefficient \(n\), hence \(c\mid n\).

In the successive product basis for the monic quotient, multiplying the \(j\)-th product by \(X-u_{j+1}\) gives the next product, with the last one zero in the quotient.
This proves triangularity even for repeated roots.
The unit determinants modulo \(A\) and \(B\) give integral inverses which survive reduction at every prime.
The quotient by the monic polynomial \(A-YB\) remains free of rank \(a\) after reduction.
Even if \(H\) loses degree, its reduction is nonzero and any root is algebraic over the constant field.
A common root with \(A-YB\) would force both \(A\) and \(B\) to vanish by transcendence of \(Y\).
Thus the determinant for \(H\) remains nonzero over every \(\mathbb F_p(Y)\), including when the reduction is constant.
Replacing \(H\) by \(W=cH\) scales all \(a\) columns by \(c\), so the content of \(\operatorname{Res}_X(A-YB,W)\) is exactly \(c^a\).
Reversing the resultant contributes \((-1)^{ah}\), and extracting the \(h\) linear factors in \(Y\) gives absolute leading coefficient
\[
 (n/c)^a\prod_{H(\xi)=0}|B(\xi)|=(n/c)^n|\operatorname{Res}(H,B)|.
\]
The reciprocal quadratics retain all multiplicities, including double roots at the endpoints, and each contributes \(\rho(f(\xi))\) in addition to the single global term \(\log L\).

Both factors of \(L\) are positive integers, giving the gap \(\log 2\) when \(L>1\).
When \(L=1\), the identity \(A'B-AB'=nGH\) reduces to \(A'B=0\) modulo \((n,A)\) and to \(AB'=0\) modulo \((n,B)\).
For all \(n>1\), including composite \(n\), the integral inverses still work and the two derivatives already have degrees below those of their respective monic moduli.
This proves divisibility coefficient by coefficient, with \(n=1\) immediate.
It gives \(n\mid b\) and \(U\in\mathbb Z[X]\) by monic division.
At each finite pole \(H(r)=-A(r)U(r)\), so taking the product with weights \(m_r\) gives necessity in (4).
Conversely \(X^nB+1\) has value one at every finite pole and \(W/n=X^{n-1}BS-U\) is monic integral under (4).
At each root \(r\) of \(B\) this monic polynomial has value \(-U(r)\), giving the required unit resultant and hence \(L=1\).

### Exterior inverses and logarithmic area

The ellipse identity determines \(\rho\) continuously, and (1) bounds every finite critical height by \(\mu\).
At \(t=0\) the derivative in \(V\) of the equation at infinity is \(n\) at \(V=1\), and that of the finite pole equation is \(-e\kappa_r^{e-1}B_r(r)\ne0\) at \(V=\kappa_r\).
Only the selected root needs to be simple there.
For \(t\ne0\) inside the stated disk the leading coefficients in the two charts are respectively one and \(t^a\), and a collision would have critical height \(e_p\log(1/|t|)>\mu\).
On the small separating circle the perturbation is strictly smaller than the original modulus by compactness.
Rouché's theorem and the contour integral therefore give one holomorphic root even at the initial parameter, where other roots may coalesce or escape.
A finite chain along each radius persists for nearby endpoints because the compact subsegments stay in their chosen neighborhoods and the local roots agree near each join.
This justifies holomorphic dependence throughout the disk.

For a common multiple \(N\) the \(a\) entries in (6) separate near infinity by their pole limits and their distinct leading coefficients at each pole.
Simplicity makes a coincidence open as well as closed on the connected exterior, so those entries exhaust each fiber there without repetition.
Uniqueness of the exterior quadratic root then gives injectivity within each chart and disjointness between charts.
The derivative in (5) never vanishes there.
For \(s>\mu\) the resulting circles cover the full level, and the smaller-radius side maps to \(\Omega_s\).
It stays on the left for increasing angle, including on the clockwise curves around finite poles.

The closure of \(\Omega_s\) avoids all poles and is compact.
The normalized factors in (7) extend without zeros to the reciprocal disks with value one at zero, using \(\kappa_r^{m_r} B_r(r)=A(r)\).
Thus their logarithms have convergent power series, while \(d\arg B\) on the original domain is single-valued even around a hole.
The oriented slice contributions in (8) give \(\partial_x(vv_x)+\partial_y(vv_y)\) with both signs positive.
Each coordinate is nonconstant and real analytic on its parameter circle, so splitting at its finitely many stationary points justifies integration over the slices.
Harmonicity reduces the integrand to \(|B'/B|^2\).

Absolute uniform convergence on each chosen circle permits multiplication and integration after differentiation.
The angular derivative of each imaginary logarithmic mode is \(-j u_j\), giving the negative diagonal term \(-\pi j|d_{p,j}|^2R_p^{-2j}\) and zero mixed terms.
The constant terms from the finite poles contribute \(-\sum_r m_r\log|A(r)|=0\) by the unit resultant, and the sum of \(q_p^2/e_p\) is \(b^2/n+b\).
These signs and weights give (9) without any assumption of injectivity for \(B\).

### Coefficient, exceptional case and scope

Assume \(L=1\), so \(k=b/n\) is a positive integer.
The recurrence gives \(C_k(J(v))=v^k+v^{-k}\), and the monic terms of degree \(ka=(k+1)b\) in \(E\) cancel.
For \(k\ge2\) reduction modulo the nonconstant \(B\) leaves the unit \(A^k\).
For \(k=1\) the remaining polynomial is \(A-B^2-1\).
When \(E\ne0\), differentiating the integral expression in \(A,B\) gives \(n\mid\alpha\deg E\), hence \(n\mid j\alpha\) even if \(\deg E=0\).
Since \(j>0\) and \(\alpha\) is a nonzero integer, \(j|\alpha|^2\ge n\).

On the infinity branch \(E(x_\infty)/V^k\) starts with \(\alpha w^{b-j}\) and \(1-w^{-b}V^{-1}\) tends to one.
The first term of \(V/w^b-1\) is therefore \(-\alpha w^{-j}\), unchanged on taking the normalized logarithm.
Keeping just this term of (9) and using \(j\le nk(k+1)\) gives \(e^{-2sk(k+1)}\le 2sk(k+1)\).
Only these scalar expressions pass to \(s=\mu\), which requires no boundary convergence at the critical level.
With \(t=2\mu k(k+1)\), the inequalities \(1-t\le e^{-t}\le t\) give exactly (2).

If \(E=0\), differentiation gives \(H=(B^2-1)U\) with \(b=n\) and \(U\) monic of degree \(\ell-1\).
The multiplication determinant gives integral monic \(Q\), with \(|Q(0)|=1\) by (4), also for the empty product \(U=1\).
The \(B=\pm1\) fibers each have total multiplicity \(b\) in \(B^2-1\) and lift to double unit roots.
Any common zero with \(U\) contributes separately with its additional multiplicity.
For the remaining product the real logarithms of \(|B(\xi)|\) sum to zero, so their absolute values sum to twice their positive parts, proving (3).

For a single finite pole, integrality of \(r\) and \(A(r)=\pm1\) give \(c\mid b\) from \(W(r)\).
The two factors in \((n/c)^n(b/c)^b\) force \(n=b=c\) at \(L=1\), giving the stated \(1/8\) alternative and zero in the exceptional case.
For \(B=X^n\) the two given numerators yield respectively the empty exceptional product and \(H=X^{3n}-2\).
In the latter example the critical values have cube \(27/4\), each with multiplicity \(n\), giving \(D=(4Y^3-27)^n\).
For \(B=X^n(X-1)^n\) the values of \(2X-1\) verify (4) and \(k=2\) gives \(1/24\).

These bounds concern the entire lifted polynomial.
On any sequence of positive measures tending to zero, \(L=1\) eventually, \(k\) must diverge along any infinite nonexceptional subsequence, and \(m(Q)=\mu/2\) along the exceptional tail.
The estimate still depends on \(k\) and supplies no positive uniform gap for \(Q\) or for individual factors.
This is an intermediate proof review only and makes no Task decision.

### Source coverage

I checked the cited local passages and accept the source inputs within the scopes recorded below.
JT26 §2 supplies the convention as made explicit in its audit.
Hun74, Lemma III.6.11 applies over \(\mathbb Z\), where reduction modulo a prime also directly verifies primitivity of the product.
Den09, arXiv v1, §1, pages 1–2, supplies the natural logarithm and Haar probability normalization.
The Den09 audit deduces the root sum from Hay59, Part I, §1.2, pages 3–4, formula (1.2).
Removing a monomial at zero preserves the integral and gives a nonzero center value.
Interior Jensen terms cancel the negative root logarithms, and boundary zeros have integrable logarithms and zero correction.
The centered formula and boundary argument suffice despite the recorded display issues in the electronic edition.
Sha23, Corollary 7.44 applies to the two polynomials in \(V\) on a neighborhood of the closed separating disk with the strict inequality proved above.
Hay59, Part III, §3.1, supplies only the comparison with angular orthogonality for a univalent Laurent series.
My source checks used the recorded edition and passage evidence in the local audits.
I did not reopen the original volumes or independently audit their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v3.md#origin) | I checked how the cited polynomial calculations motivate the use of all poles. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the hypotheses, multiplicities, total logarithmic measure and all conclusions (1) through (4). |
| [Finding](#finding) | [Primitive elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the finite critical divisor, reduction at every prime, content, resultant sign and reciprocal lift. |
| [Finding](#finding) | [Denominator criterion](../../claims/Yin_C_G1022_v3.md#denominator) | I checked derivative divisibility and both implications of the existence criterion for a prescribed denominator and degree difference. |
| [Finding](#finding) | [Exterior inverses](../../claims/Yin_C_G1022_v3.md#branches) | I checked the local charts, continuation at the central parameter, fiber exhaustion, disjointness and regularity. |
| [Finding](#finding) | [Logarithmic area](../../claims/Yin_C_G1022_v3.md#area) | I checked the boundary orientation, single-valued differential, slice integrals, Fourier weights and cancellation at finite poles. |
| [Finding](#finding) | [First discrepancy](../../claims/Yin_C_G1022_v3.md#coefficient) | I checked the nonvanishing test, degree and divisibility bounds, first logarithmic coefficient and scalar limit. |
| [Finding](#finding) | [Exceptional identity](../../claims/Yin_C_G1022_v3.md#exception) | I checked the factorization, shared roots, constant case and exact doubling of the measure. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1022_v3.md#checks) | I checked the alternative for a single finite pole and both leading coefficient tests with their multiplicities. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v3.md#scope) | I checked the necessary subsequence restrictions and limits of the full polynomial estimate. |
| [Finding](#finding) | [Polynomial construction](../../claims/Yin_C_G1022_v1.md#statement) | I checked the earlier normalization and use of the lift as context. |
| [Finding](#finding) | [Polynomial determinant](../../claims/Yin_C_G1022_v1.md#content) | I compared the primitivity argument with the additional coprimality requirement in the rational case. |
| [Finding](#finding) | [Polynomial inverse](../../claims/Yin_C_G1022_v1.md#branch) | I checked how v3 adapts the radial continuation in v1 when simplicity at zero is needed only for the chosen root. |
| [Finding](#finding) | [Polynomial area](../../claims/Yin_C_G1022_v1.md#area) | I checked the slice argument used for each regular analytic boundary component. |
| [Finding](#finding) | [Simultaneous powers](../../claims/Yin_C_G1022_v2.md#operator) | I checked the earlier area comparison as context only. |
| [Finding](#finding) | [Root motion](../../claims/Yin_C_G1020_v4.md#motion) | I checked the local integral for a single separated root used in the inverse construction. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power and root multiplicities in the convention for §2 of the first arXiv version. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral with Haar probability measure and natural logarithms in §1 of the first arXiv version. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and zeros at the center or on the circle. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign and boundary terms in Part I, §1.2, formula (1.2) of the TIFR electronic edition. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for the primitive integral multiples of the monic factors. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary condition and zero count with multiplicity in Corollary 7.44 on pages 83–84 of the May 2023 notes. |
| [Finding](#finding) | [Hay59 area comparison](../literature/Hay59/readme.md#area) | I checked the limited use of Part III, §3.1, pages 74–77 for the comparison with the univalent annular formula. |
