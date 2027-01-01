---
author: Yin
---

# Critical values at several poles and the logarithmic area estimate

## Finding

I found no unresolved gap in the full argument of [Yin C G1022 v3](../../claims/Yin_C_G1022_v3.md#statement), including (1)–(4).
The bound \(1/(4k(k+1))\) applies to the whole lift in the monic case outside \(k=1,\ A=B^2+1\).
The remaining exceptional measure is exactly \(2m(Q)\) and can vanish even with several finite poles.

I conducted this independent review for Sheng Yin at 2027-01-01T05:27 UTC as a separately assigned Codex agent with no role in developing the proof.
I checked the entire working file with SHA-256 `099A8ED77B04233149F8773186913E6CDA536F71D35CE0340DB810308E1526E0`.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories and selectors excluded.
I received the requested stress tests and had no proposer dialogue, author defense or prior review verdict.
I then checked the source evidence at the interfaces below.
The earlier project arguments supply comparisons and methods that v3 justifies locally.
This finding uses no earlier project verdict and makes no Task assessment.

### Elimination and arithmetic

At a root \(r\) of multiplicity \(m_r\), the logarithmic derivative \(B'/B\) has residue \(m_r\), so \(B'/G\) takes the value \(m_rS'(r)\).
Thus \(W(r)=-m_rA(r)S'(r)\ne0\).
At every other finite point the order of vanishing of \(W\) is the local degree of \(f\) minus one.
As a count check, adding the pole contributions gives \(h+\sum_r(m_r-1)+(n-1)=2a-2\).
A coincident critical value retains all contributions.

The triangular multiplication basis works with repeated roots, and the monic quotient has a free power basis after reduction.
At each prime the reduced \(H\) is nonzero, even when constant, and a common root with \(A-YB\) would be algebraic over the constant field and annihilate both \(A\) and \(B\).
The unit resultant excludes that event.
The determinant for \(H\) is therefore primitive, and the scalar \(c\) in \(W\) contributes exactly \(c^a\).
The leading coefficient of \(\operatorname{Res}_X(A-YB,H)\) before sign normalization is
\[
 (-1)^{ah+h}(n/c)^{a-b}\operatorname{Res}(H,B).
\]
Here reversal supplies \(ah\) sign changes and selecting \(-YB\) supplies \(h\) more.
The nonzero leading term gives degree \(h\) and the lift has degree \(2h\) with both end coefficients \(L\).
The reciprocal pairs give (1), including double roots at the endpoints and the contribution \(\log L\ge\log 2\) if \(L>1\).

For \(L=1\) integrality forces \(c=n\) and a unit resultant for \(H,B\).
The multiplication inverses over the integers descend modulo composite \(n>1\) as well.
In \((\mathbb Z/n\mathbb Z)[X]/(A)\) the identity \(A'B-AB'=nGH\) gives \(A'B=0\), and the inverse of \(B\) gives \(A'=0\).
Reduction modulo \(n\) and \(B\) likewise gives \(B'=0\) by invertibility of \(A\).
The degrees of the derivatives make the vanishing coefficientwise.
Divisibility is automatic for \(n=1\).
Thus \(n\mid b\) and monic division gives integral \(U\).
Taking the products of \(H(r)=-A(r)U(r)\) with exponents \(m_r\) proves necessity in (4).
Conversely \(A=X^nB+1\) takes value one at every root of \(B\), and \(W/n=X^{n-1}B^2/G-U\) is monic integral with values \(-U(r)\).
This forces exactly \(c=n\) and \(L=1\).

### Branches and oriented area

The ellipse identity makes \(\rho\) continuous and proper, and every summand of (1) is nonnegative.
At \(t=0\) the derivative \(F_V\) equals \(n\) at the selected infinity root and \(-e\kappa_r^{e-1}B_r(r)\ne0\) at each finite choice.
The other roots may coalesce or escape there.
On a small fixed circle about the selected root, compactness gives \(\sup |F(t,V)-F(t_0,V)|<\min |F(t_0,V)|\) for nearby parameters.
The disk comparison preserves count one, and the residue of \(V F_V/F\) at that simple root is its value of \(V\).
The resulting integral is holomorphic in the parameter by uniform separation on the circle.

For nonzero \(t\) in the indicated disk, degree \(a\) persists and a multiple root would give a critical value \(y\) with \(\rho(y)=e_p\log(1/|t|)>\mu\).
Local uniqueness at each join of the finite radial subdivision persists for nearby endpoints, so radial continuation gives a holomorphic choice even at the center.
In (6) the rotations separate by their leading terms and any meeting would persist on the connected exterior by local uniqueness.
The \(a\) entries exhaust the fiber, and uniqueness of the exterior quadratic root then gives injectivity and disjointness.
Differentiating (5) gives regular curves since \(|w|>1\).

For \(s>\mu\) the level circles exhaust the boundary, with the smaller-radius side locally inside \(\Omega_s\).
The simple local expansions extend \(x_p\) injectively across \(w=\infty\) with value \(p\).
The closed exteriors \(|w|\ge R_p\) with infinity included therefore map to disjoint closed topological disks on the sphere.
Thus the outer curve runs counterclockwise and the finite holes run clockwise.
The periods of \(d\arg B\) divided by \(2\pi\) are \(b\) and \(-m_r\), agreeing with the residues and these orientations.
The function \(v=\log|B|\) and the argument differential are smooth near the closure.
On every slice interval the right minus left and upper minus lower contributions integrate \(\partial_x(vv_x)\) and \(\partial_y(vv_y)\) respectively, including intervals separated by holes.
Each coordinate is nonconstant and real analytic on its parameter circle, so only finitely many tangencies need to be omitted in these slice integrals.
Harmonicity gives (8) with the positive sign.

After removing \(\eta_pw^{q_p}\), the quotient is zero-free in the \(t\)-disk and equals one at the center.
The logarithm in (7) therefore has zero constant term.
At radius \(R_p\) strict interior convergence in \(t\) permits differentiation and termwise integration.
Taking the imaginary part of \(-ij d_{p,j}w^{-j}\) gives \(-j u_j\).
Hence each square contributes \(-\pi j|d_{p,j}|^2R_p^{-2j}\) to the boundary integral.
At a finite pole (5) gives \(B(x_r)\sim A(r)w^{-m_r}\), so the constant part of \(v\) on its circle is \(\log|A(r)|-s\).
The constants give \(-\log|\operatorname{Res}(B,A)|=0\) after summing the weighted logarithms, and \(\sum_p q_p^2/e_p=b^2/n+b\).
This verifies both the sign and the factor of two in (9).

### Discrepancy and exceptional fibers

The recurrence gives \(C_k(J(v))=v^k+v^{-k}\).
Only \(A^k\) and \(B^{k+1}\) reach degree \((k+1)b\), and their leading terms cancel.
For \(k\ge2\) the class of \(E\) modulo \(B\) is the unit \(A^k\) in a nonzero ring.
For \(k=1\) vanishing is exactly \(A=B^2+1\).
When \(E\ne0\) we have \(1\le j\le nk(k+1)\), and \(n\mid\alpha\deg E\) follows from the chain rule, also trivially for a constant.
Since \(n\mid b\), the integer \(j\alpha\) is a nonzero multiple of \(n\) and \(j|\alpha|^2\ge n\).

At infinity \(E(x_\infty)/V^k\sim\alpha w^{b-j}\) since \(x_\infty\sim w\) and \(V\sim w^b\).
The factor \(1-w^{-b}V^{-1}\) tends to one, so even for \(j>2b\) the first term of \(V/w^b-1\) is \(-\alpha w^{-j}\).
Taking the normalized logarithm preserves that term.
Keeping this term in (9) gives \(n e^{-2sk(k+1)}\le j|\alpha|^2 e^{-2js/n}\le 2snk(k+1)\).
Only scalar continuity is needed as \(s\downarrow\mu\), including at zero.
With \(t=2\mu k(k+1)\), the inequalities \(1-t\le e^{-t}\le t\) prove (2).

In the exceptional case \(H=(B^2-1)U\) adds the multiplicities of both factors at common roots.
The monic integral \(U\) gives the characteristic polynomial \(Q\) of multiplication by \(B\) modulo \(U\), with the empty product one when \(U=1\).
Its constant term has modulus one by (4).
The \(2b\) roots from \(B^2-1\) lift to double unit roots, and the remaining pairs contribute \(\sum_{U(\xi)=0}\bigl|\log|B(\xi)|\bigr|\).
The signed logarithms sum to zero, proving (3).

### Exact tests and limits

For \(B=X^2+1,\ A=B^2+1\), one has \(H=X^3(X^2+2)\) and the primitive determinant before sign normalization is \((2-Y)^3(2+Y)^2\).
At zero the local degree is four since \(f-2=(B-1)^2/B\).
Here \(U=X,\ Q=T-1\) and the lift is \((z-1)^6(z+1)^4\) with zero measure.
The region is \(e^{-s}<|X^2+1|<e^s\).
The substitution \(u=X^2+1\) covers that annulus twice off the one branch value, so the integral in (8) is twice the integral of \(|u|^{-2}\) there, equal in total to \(8\pi s\).
On the branches \(B(x_p)\) equals \(w^2\) at infinity and \(w^{-1}\) at both finite poles, in agreement with (9).

For \(B=X^2-X-1,\ A=XB+X\), the two values \(A(r)=r\) have unequal moduli with product of moduli one.
This tests cancellation across different holes.
For \(B=X^2(X-1)^3,\ A=XB+1\), the pole orders are \(1,2,3\) and (6) with \(N=6\) gives six distinct sheets.
Here \(G=X(X-1)^2\) and \(U=5X-2\), giving \(L=2^2 3^3=108\) and \(\sum q_p^2/e_p=25+2+3=30\).

For \(B=X^n,\ A=X^{2n}-1\), one has \(L=1,\ E=-2,\ j=2n\) and \(V-V^{-1}=w^n+w^{-n}\), giving \(d_{\infty,2n}=2\).
For a single finite pole, \(r\) is rational by the subleading coefficient and integral by monicity.
Then \(A(r)=\pm1\) and \(W(r)=-bA(r)\) force \(c\mid b\), so \(L=(n/c)^n(b/c)^b=1\) forces \(b=c=n\), yielding the stated \(1/8\) alternative.
I also obtain \(D=(4Y^3-27)^n\) from \(v^3=2,\ y=3v/2\) in the \(X^{2n}\) denominator example, and \(U(0)=-1,\ U(1)=1\) for \(X^n(X-1)^n\), giving the asserted \(1/24\) bound.

Replacing \(A\) by \(A+mB\) for integral \(m\) preserves \(W\) and both resultant conditions while translating all finite critical values by \(m\).
Thus the denominator test permits unbounded critical sums.
Positive measures tending to zero require eventual monicity, then diverging \(k\) along any infinite nonexceptional subsequence and positive \(m(Q)\) tending to zero along any infinite exceptional one.
The argument leaves open a gap uniform in \(k\), a gap for positive \(m(Q)\), the measures of individual factors and the representation of general shrinking sequences.

### Source scope

I found the cited evidence sufficient for the uses below and accepted the stated source inputs at those scopes.
I checked the local source records and the substitutions without independently rereading the original publications or auditing their full proofs.
The centered Jensen formula applies to \(P\) and \(Q\) at radius one because both polynomials are entire and have nonzero constant terms.
Its interior corrections cancel the negative root logarithms and boundary zeros are integrable.
The logarithmic area argument is local to v3 and requires no univalence of \(B\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1022_v3.md#origin) | I checked the roles of the polynomial comparisons and the proposed cancellation at the finite poles. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the hypotheses, multiplicities, leading coefficient, bounds, exception and existence criterion. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked ramification, determinant primitivity at every prime, the reversal sign and the reciprocal lift. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G1022_v3.md#denominator) | I checked derivative divisibility and both directions of (4) with repeated roots allowed. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked the rescalings, contour residues, continuation, common parametrization and exhaustion of fibers. |
| [Finding](#finding) | [Area](../../claims/Yin_C_G1022_v3.md#area) | I checked all boundary components, orientations, logarithms, slice integrals and Fourier weights in (7)–(9). |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G1022_v3.md#coefficient) | I checked the degree loss, divisibility, logarithm coefficient and scalar limit in (10) and (2). |
| [Finding](#finding) | [Exception](../../claims/Yin_C_G1022_v3.md#exception) | I checked the factorization, shared roots, unit constant term and doubling in (3). |
| [Finding](#finding) | [Checks](../../claims/Yin_C_G1022_v3.md#checks) | I checked the one-pole restriction, the nonmonic example and the two-root construction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v3.md#scope) | I checked the subsequence implications and the limits of the estimate for the full lift. |
| [Finding](#finding) | [G1022 v1 statement](../../claims/Yin_C_G1022_v1.md#statement) | I compared the polynomial normalization and multiplicity convention only. |
| [Finding](#finding) | [G1022 v1 content](../../claims/Yin_C_G1022_v1.md#content) | I checked how the primitive determinant calculation extends to the rational pencil. |
| [Finding](#finding) | [G1022 v1 branch](../../claims/Yin_C_G1022_v1.md#branch) | I compared the radial continuation with the separate selected roots over the poles. |
| [Finding](#finding) | [G1022 v1 area](../../claims/Yin_C_G1022_v1.md#area) | I checked the slice argument as used on multiple boundary curves. |
| [Finding](#finding) | [G1022 v2 operator](../../claims/Yin_C_G1022_v2.md#operator) | I checked the simultaneous powers comparison in the introduction only. |
| [Finding](#finding) | [G1020 v4 motion](../../claims/Yin_C_G1020_v4.md#motion) | I checked the contour formula for a separated simple root used in (5). |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant convention in the record for arXiv v1, §2, including the leading power. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization from arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the record’s deduction of the total one-variable sum with its leading term. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and boundary zeros in the TIFR record for Part I, §1.2, pp. 3–4, (1.2). |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11, pp. 162–163, over the integers for the scaled factors of the monic denominator. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 of the May 2023 notes, pp. 83–84, for the strict disk comparison with multiplicity. |
| [Finding](#finding) | [Hay59 area](../literature/Hay59/readme.md#area) | I checked the comparison with TIFR Part III, §3.1, pp. 74–77, at the level of angular orthogonality. |
