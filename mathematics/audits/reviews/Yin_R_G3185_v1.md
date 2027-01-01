---
author: Yin
---

# Critical value measures for the coprime orders in C1022 v4

## Finding

I found no mathematical gap in the full construction or either lower bound in C1022 v4.
The strict bound in (3) holds for every stated numerator, including those with a nonmonic lift.
When the orders include \(2,3\), three finite poles suffice for (5).

I conducted this isolated independent review for Sheng Yin at 2027-01-01T05:35 UTC as a separately assigned Codex agent with no role in developing the proof.
I checked the entire working candidate through its final scope paragraph, with SHA-256 `7C69B9CA371F46D51166CDF888EBACFEFC2263D882ACB26E84F17416F7ACB18C`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories and selectors withheld.
I received the requested checks and had no development dialogue or author defense.
I then checked the applicable input decisions, review evidence and local source records.
The [decision in v3](../../claims/Yin_C_G1022_v3.md#decision-critical-values-at-all-poles) was appended during this review.
I verified that the first 424 lines of v3 retain the exact SHA-256 `099A8ED77B04233149F8773186913E6CDA536F71D35CE0340DB810308E1526E0` of the mathematical file I read, also identified by [R3178](Yin_R_G3178_v1.md#finding) and [R3179](Yin_R_G3179_v1.md#finding).

### Orders, resultants and both signs

With \(N=\prod_i a_i\), the identity \(N/n=\sum_i N/a_i-N\) makes \(N/n\) an integer divisor of \(N\) coprime to every \(a_i\), hence one.
The sum forces \(t\ge3\), and the smallest three orders have product at least \(30\) since the only smaller possible distinct triple is \(2,3,4\).
In (4) each order through \(k\) is congruent to one modulo all earlier orders and the final one is congruent to minus one modulo each.
The telescoping sum through \(k\) is \(1-1/N_k\), giving (1) after adding \(1/(N_k-1)\).
The initial values \(N_2=6\) and \(N_3=42\) give the two displayed examples.

The nontrivial root sets are simple and disjoint, so \(G=\gcd(B,B')\) is monic and \(S=(X-1)\prod_i Q_{a_i}\).
The degree \(1+nt-\sum_i n/a_i=n(t-1)\) gives every prescribed ratio in (4).
The count \(1+\sum_i(a_i-1)\) of distinct finite poles grows with \(t\).
At \(-1\) in (4), vanishing through order \(v-1\) for a polynomial with \(v\) nonzero terms would annihilate the signed coefficients by a square Vandermonde matrix on their distinct degrees, using the powers of \(X\,d/dX\) from zero through \(v-1\).
Thus the multiplicity \(n/2\) requires at least \(n/2+1\) terms.

In \(B'/(nB)\) the separate term in \(1/(X-1)\) from expanding the quotients has coefficient \(1/n-\sum_i1/a_i=-1\).
Multiplication by \(S\) gives the integral expression (6), with \(U(1)=1\).
At each nontrivial \(d\)-th root for \(d=a_i\) only the \(i\)-th summand survives.
For \(j\ne i\), exponentiation by \(a_j\) permutes this whole root set, including roots of smaller order.
Its inverse exponent gives the polynomial inverse in the proof, and the permutation gives the exact product one in (7).
The powers of \(r\) have modulus one, so the absolute product remains one after weighting by \(n/d\).

For \(A=X^nB+\varepsilon\), \(\varepsilon=\pm1\), the values at the finite poles are \(\varepsilon\) and \(A'/n=X^{n-1}B+X^nGU\).
The terms containing \(X^nBB'\) cancel, leaving \(W/n=X^{n-1}BS-\varepsilon U\).
Its leading coefficient is one and its values at the finite poles are \(-\varepsilon U(r)\).
Thus \(c=\operatorname{cont}W=n\) and the resultant of \(W/n\) with \(B\) has absolute value one for both signs.

### Elimination and continuation

For a general pair in v3 put \(a=\deg A\), \(b=\deg B\) and \(H=W/c\).
The leading term of \(W=A'S-AB'/G\) is \(nX^h\), and \(W(r)=-m_rA(r)S'(r)\ne0\).
Away from the poles \(G/B^2\) is nonzero, so \(f'=GW/B^2\) gives precisely the finite critical multiplicities.
Multiplication by \(X\) is triangular on the successive partial products of the monic modulus's linear factors, giving the root product determinant even with repeated roots.
In the free quotient by \(A-YB\) the multiplication determinant for \(H\) is primitive.
Indeed the unit resultant keeps \(A,B\) coprime modulo every prime, while any root of the nonzero reduction of \(H\) is algebraic over the constant field and could satisfy \(A-YB=0\) only by annihilating both.
A constant nonzero reduction is already invertible.
Replacing \(H\) by \(W\) scales the determinant by \(c^a\).
Reversal of the resultant contributes \((-1)^{ah}\), and choosing the \(h\) factors of \(-YB\) gives the signed leading coefficient \((-1)^{ah+h}(n/c)^n\operatorname{Res}(H,B)\) before the sign choice for the primitive part.
Consequently \(L=\operatorname{lc}P\ge1\), with \(L=1\) for both special numerators.
Conversely \(L=1\) forces \(c=n\), and the unit multiplication determinants let one cancel \(B\) modulo \((n,A)\) and \(A\) modulo \((n,B)\) in \(A'B-AB'=nGH\).
The degrees then give coefficientwise divisibility of both derivatives by \(n\), with \(n=1\) immediate.
Monic division gives integral \(U\), and \(H(r)=-A(r)U(r)\) gives the unit resultant in v3 (4).
Each quadratic \(z^2-f(\xi)z+1\) contributes its full exterior logarithm, including zero at \(f(\xi)=\pm2\).
Together with \(\log L\) this bounds every finite critical height by \(\mu\).

Write \(u=1/w\).
At \(u=0\) the rescaled equation for \(X=V/u\) is \(V^a-V^b=0\), with derivative \(n\) at the chosen root \(V=1\).
For \(X=r+uV\) the equation at zero is \(A(r)-V^{m_r}B_r(r)=0\), with derivative \(-m_r V^{m_r-1}B_r(r)\ne0\) at each choice.
For \(0<|u|<e^{-\mu/e_p}\) both equations retain degree \(a\), and a repeated root would have critical height \(e_p\log(1/|u|)>\mu\).
On a circle separating a chosen simple root the perturbation is uniformly smaller than the original modulus for nearby parameters.
The disk comparison preserves count one, and integrating \(VF_V/F\) for the corresponding equation \(F=0\) recovers the holomorphic root after division by \(2\pi i\).
A finite subdivision along a radius keeps the same local matches for nearby endpoints, including the initial choice at zero.

For a common multiple \(N\) of the orders, the \(n+\sum_r m_r=a\) entries \(x_p(\zeta v^{N/e_p})\), \(\zeta^{e_p}=1\), separate near infinity by their pole limits and rotated leading coefficients.
Any coincidence persists locally by simplicity and is closed on the connected domain \(|v|>e^{\mu/N}\).
Thus all entries remain distinct.
Equality of two images forces equality of the exterior powers by uniqueness of the quadratic root outside the unit circle.
Taking a common \(N\)-th root now forces the same pole and parameter.
The derivative of \(w^{e_p}+w^{-e_p}\) never vanishes there, so all branches are regular.

### Areas and constants

For \(s>\mu\) each finite branch extends injectively across its center since every other image point has finite \(f\)-value.
The disks have radii \(e^{-s/m_r}\) in the reciprocal coordinate.
Angular integration of the squared derivative and radial integration against \(v\,dv\) give \(\pi j|b_{r,j}|^2e^{-2js/m_r}\) per mode.
The first mode has \(|b_{r,1}|^2=|A(r)/B_r(r)|^{2/m_r}\).
This includes the simple pole at \(1\), where \(|A(1)|=1\) and \(B_1(1)=\prod_i a_i^{n/a_i}\).

The infinity branch covers a neighborhood of infinity and maps the closed exterior injectively, with a conformal extension across the circle.
Increasing angle leaves its bounded complement on the left.
Integration by parts reduces the oriented area to \(\int x\,dy\), with the right endpoints of horizontal slices contributing positively.
The nonconstant analytic height has finitely many stationary points, so the slice computation applies off finitely many levels.
In the boundary integral the leading mode contributes \(e^{2s/n}\) after division by \(\pi\), the constant contributes zero and each negative mode contributes \(-j|c_j|^2e^{-2js/n}\).
All series used here converge uniformly with their derivatives on the chosen circles.
The disjoint finite images fit in this complement, giving (8) after division by \(e^{2s/n}\) and passage to the limit in the finite sum of first modes.

For each \(d=a_i\) the absolute product of the numerator values is a positive integer by the multiplication determinant modulo the monic \(Q_d\).
The unit resultant forces every such product and \(|A(1)|\) to equal one.
For orders \(2,3\) conjugation therefore gives modulus one at all three roots.
For \(d\ne2\) the orders are odd and give \(Q_d(-1)=1\).
At a nontrivial cube root \(r\), every order \(d\ne3\) gives \(r^d=r\) or \(\bar r\), so \(|Q_d(r)|=1\).
Since \(|Q'_3(r)|=|r-1|=\sqrt3\) at the latter roots, the absolute local denominators are \(2\) at \(-1\) and \((\sqrt3)^{1+n/3}\) at each cube root.
Their three terms in (8) sum to \(2^{-4/n}e^{-6\mu/n}+2\cdot3^{-1-3/n}e^{-8\mu/n}\).
Since \(16\le27\) and \(\mu\ge0\), this is at least \((5/3)3^{-3/n}e^{-8\mu/n}\), proving (5).

For general \(d\) the product of \(|r-1|\) is \(d\), so the product of \(|Q'_d(r)|\) is \(d^{d-2}\).
Equation (7) removes all cross factors from the product, giving \(d^{d-2+d/n}\) in (11).
Taking the geometric mean over exactly \(d-1\) roots yields the exponent \(-2(d-2+d/n)/(d-1)\) of \(d\) and the exponential cost \(2(d+1)\mu/n\) in (12).
Only the product of numerator moduli is needed here.

For \(d=2\), \(n\ge30\) gives \(g_2\ge(13/15)(2/3)>1/2\).
For \(d\ge3\), \(n/d\ge6\) gives \(2(1-d/n)\ge5/3\).
The logarithmic inequalities in the proof give the lower bound \((d-3)(4d-1)/(3d(d-1)(d+1))\) for \(g_d-1/d\), including \(d=3\).
Putting \(q=1+1/n\), the tangent bound \(e^x\ge1+x\) gives \(2(t+q)\mu/n\ge1/n+\sum_d1/d^2\).
The sum of squares is at least \(q^2/t\), so the right side exceeds \(1/t\), while \(t+q<t+2\).
This gives strictness in (3), even at \(t=3,n=30\).
The bound \(30\cdot2^{t-3}\ge2t(t+2)\) follows from equality at three and \(2t(t+2)-(t+1)(t+3)=t^2-3>0\).

Allowing an order one leaves exactly one further order \(n\), since each remaining reciprocal is at least \(1/n\).
For \(B=X^n-1\) and \(A=B^2+1\), \(W/n=X^{n-1}(B^2-1)\) is monic and takes values of modulus one at the finite poles.
Its zeros have \(B=\pm1\), including \(B(0)=-1\) when the first factor vanishes.
The lift has \(L=1\) and only the roots \(\pm1\), giving zero measure also for \(n=1\).

### Source evidence and limits

I found the cited local source evidence sufficient at the indicated editions and passages.
JT26 §2 supplies the convention made explicit in its audit, and Hun74 Lemma III.6.11 applies over the integers to the primitive multiples of the monic rational factors in v3.
Den09 v1 §1 fixes the probability normalization and natural logarithm.
The root sum follows in the Den09 audit from Hay59 Part I, §1.2, (1.2) at radius one since \(P(0)=L\ne0\), interior logarithms cancel and boundary zeros are integrable with zero correction.
Sha23 Corollary 7.44 applies to the strict comparison of polynomials on the closed separating disk.
The calculations above check the weights and signs directly in view of the display issues recorded for Hay59 Part III, §3.1.
I used the local source inspections without reopening the original publications or independently auditing their full proofs.
This intermediate review covers total measures of the stated lifts and leaves other denominators, individual factor measures and the general Lehmer problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction context](../../claims/Yin_C_G1022_v4.md#origin) | I checked the claimed range of degree ratios against the monicity criterion in v3. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v4.md#statement) | I checked (1) through (5), the quantifiers on the numerators and the full measure including the leading coefficient. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1022_v4.md#orders) | I checked the recursion, pole and coefficient counts, integrality, products with multiplicities and both numerator signs. |
| [Finding](#finding) | [Pole images](../../claims/Yin_C_G1022_v4.md#area) | I checked (8) through (10) at every pole, the orientation at infinity, disjointness and the limit in the finite sum. |
| [Finding](#finding) | [Three poles](../../claims/Yin_C_G1022_v4.md#three) | I checked the integer products, the three individual sizes and the logarithmic lower bound (5). |
| [Finding](#finding) | [All orders](../../claims/Yin_C_G1022_v4.md#products) | I checked the derivative products, geometric means, logarithmic estimates and strict uniform bound (3). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G1022_v4.md#scope) | I checked the order one case and the restriction to total measures of these lifts. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the degree assumptions, the leading term and critical heights in (1), and the criterion (4). |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the monic quotient determinant, primitive content, signs, multiplicities and the lift. |
| [Finding](#finding) | [C1022 v3 denominator](../../claims/Yin_C_G1022_v3.md#denominator) | I checked the unit resultant criterion and the specialization of the numerator calculation to either sign. |
| [Finding](#finding) | [C1022 v3 branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked the prescribed charts, radii, continuation, injectivity, regularity and disjointness in (5) and (6). |
| [Finding](#finding) | [C1022 v1 area](../../claims/Yin_C_G1022_v1.md#area) | I checked the identity weight in (8) on the exterior curve used in v4. |
| [Finding](#finding) | [C1022 v1 content](../../claims/Yin_C_G1022_v1.md#content) | I compared the monic determinant and the reduction argument with the rational version. |
| [Finding](#finding) | [C1022 v1 branch](../../claims/Yin_C_G1022_v1.md#branch) | I compared radial continuation with the simple initial roots selected in v3. |
| [Finding](#finding) | [C1020 v4 motion](../../claims/Yin_C_G1020_v4.md#motion) | I checked the local contour formula for a separated simple root used in v3. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the root product normalization and reversal for polynomials with multiplicities. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and all zeros. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and the boundary contributions at radius one. |
| [Finding](#finding) | [Hay59 area](../literature/Hay59/readme.md#area) | I checked the annular weights and the recorded qualifications on the enclosed area calculation. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the integral factor argument for the general monic denominator in v3. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict circle inequality and preservation of the simple root count in v3. |
