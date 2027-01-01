---
author: Yin
---

# Independent review of the common polynomial power in C1022 v6

## Finding

At 2027-01-01T06:17 UTC I found no mathematical gap in the common power conclusion (3), the area inequality (4) or the stated limits of these tests.
I reviewed the entire frozen working candidate [C1022 v6](../../claims/Yin_C_G1022_v6.md#statement) for Sheng Yin as an isolated Codex reviewer in a fresh context with no role in developing the proof.
I verified the file SHA-256 `1F7B1616EA5C51877FD4308278753AB67920E2875554ED50A5B549FE3631F120` before reading its mathematics.
I formed my findings from this body, the supplied mathematical extracts and the cited source passages without reading earlier project decisions, proof reviews, development discussions or defenses.
This finding concerns the intermediate Claim alone and makes no Task assessment.

The responsible main agent supplied the six cited sections of C1022 v5, v3 and v1 as extracts without assessments.
I checked the mathematical uses and the rendered anchor declarations in those extracts.
The following SHA-256 values identify the supplying agent's source files and were supplied with the extracts.
I did not reopen or independently hash those three files.

| Input | Supplied SHA-256 |
| --- | --- |
| C1022 v5 | `34fb287a1a29dce003af9e66a9207c90cf7c95ee859c72877d9130d6580211fe` |
| C1022 v3 | `099a8ed77b04233149f8773186913e6cda536f71d35ce0340db810308e1526e0` |
| C1022 v1 | `85d8bebe01fd08ad1c18738f324dd03f168f44c4addd442034db4d852426655c` |

### Arithmetic and critical values

For \(\ell\) distinct roots of the monic \(B\), the multiplicities in \(G\) are \(m_r-1\), so \(S\) and \(U\) are monic of degrees \(\ell\) and \(\ell-1\).
Scaling the monic rational factors \(G,S\) to primitive integer polynomials with positive leading coefficients gives a product of content one by Hun74.
Its content is also the product of those leading coefficients since \(B\) is primitive, so both are one.
The hypothesis on \(U\) now gives \(B'/b=GU\) integral.
The monic resultant with \(U\) gives the product defining \(Q\), with integral coefficients by symmetry in the roots and \(|Q(0)|=|\operatorname{Res}(B,U)|=1\).

Here \(A(r)=1\), the degree difference is \(b\), and \((A'B-AB')/(bG)=(B^2-1)U\) is monic integral with absolute resultant one against \(B\).
This verifies the exceptional normalization in v5.
Away from the poles, \(f'=B'(B^2-1)/B^2\) counts the zeros of both factors with their multiplicities even when they coincide.
The two lifts at \(B=\pm1\) have unit modulus.
Each zero \(\xi\) of \(U\) contributes the pair \(B(\xi),B(\xi)^{-1}\), whose total contribution is \(\bigl|\log |B(\xi)|\bigr|\).
The signed logarithms sum to zero by the constant term of \(Q\), so the total is \(\mu=2\tau\), including the empty product \(U=Q=1\).
In particular every finite critical value satisfies \(\rho\le\mu\).

### Branches and area

In v3 the rescaled equation at infinity has left side \(V^{2b}-V^b\) at parameter zero, with derivative \(b\) at \(V=1\).
At a finite pole the equation \(V^{m_r}B_r(r)=1\), with \(B_r=B/(X-r)^{m_r}\), has simple nonzero roots.
On the punctured parameter disk the degree is \(2b\) and a repeated root would give a critical value with \(\rho>\mu\).
On a circle isolating a chosen simple root, the polynomial perturbation is uniformly smaller than the positive minimum modulus on that circle for nearby parameters.
The disk comparison therefore keeps one root inside and the contour integral gives its holomorphic dependence.
A finite chain of these neighborhoods along a radial segment persists with the same matches for nearby endpoints, which justifies the continuation from zero.

For a common multiple \(N\) of the pole orders the rotated branches over \(J(u^N)\) give \(b+\sum_r m_r=2b\) distinct entries near infinity.
Simplicity propagates distinctness on the connected exterior domain, so these exhaust the fiber.
The unique exterior solution of \(J(v)=f(X)\) then gives injectivity and disjoint images as in v3.
The two choices for \(B(x_p(w))\) cannot meet for \(|w|>e^{\mu/e_p}\), and their limits at infinity select (2).
Thus \(\rho(f(X))=\bigl|\log |B(X)|\bigr|\) gives precisely the bounded region of (8).
For \(s>\mu\) the complete level curves are regular since \(J(w^{e_p})\) has nonzero derivative there.
The side of smaller radius lies on the left and maps inside the region, giving clockwise orientation along the inner boundaries.

For every polynomial \(F\), the identity \(d\overline F\wedge dF=2i|F'|^2\,dA_X\) gives the factor \(1/\pi\) in (8) with these orientations.
The calculation in v5 through (6) applies to any such \(F\) since the later special expansion of the polynomial part is unused.
Absolute uniform convergence on each circle also holds for the differentiated Laurent series, so angular integration gives the signed weight \(l e^{2sl/e_p}\) at index \(l\).

### Integrality and exclusion of a negative term

The inverse germ \(W\) has \(W'/W=U/S\).
Substitution gives \(W^d-H=O(1)\), whose Laurent derivative is \(O(X^{-2})\) because the constant disappears.
Multiplication by \(S/U\) loses one order, leaving an error \(O(X^{-1})\) in (5).
Monicity of \(U\) makes the expansion of \(S/U\) integral, so \(H'/d\) integral gives all coefficients of \(W^d\) through its constant term.
In the ring of series in \(X^{-1}\) truncated after index \(b\), both normalized series have integral coefficients and constant term one because \(d\ge b\).
They remain units over the integers, so the Bézout powers give (6) even for negative exponents.
Taking polynomial parts of \(Z'/h=ZU/S\) gives \(D'/h\) integral since \((Z-D)U/S=O(X^{-2})\).

If the displayed tail vanishes, multiplication by the divided difference of the \(q\)-th power gives \(B-D^q=O(X^{h-b-1+(q-1)h})=O(X^{-1})\).
This polynomial is zero, including when \(q=1\), which covers \(d=b\) and \(b=1\).
Otherwise a first term \(aX^{-j}\) gives leading difference \(qaX^{b-h-j}\) and first negative coefficient \(-a\) after composition of \(D\) with \(\psi\).
Integrality of \((B-D^q)'/b\) yields \(b\mid (b-h-j)qa\), which reduces to \(h\mid ja\) since \(b=qh\).
When \(b-h-j=0\) the latter divisibility follows directly from \(j=b-h\).

All finite branches give nonpositive terms for \(D\).
Dividing by the sole positive term \(h e^{2sh/b}\) and retaining the first \(b-h\) negative indices at infinity gives the weights \((k/h)e^{-2s(h+k)/b}\).
The exponential is at least \(e^{-2s}\), so the finite unweighted sum is at most \(e^{4\tau}<2\) on taking \(s\downarrow2\tau\).
This limit needs no boundary convergence at the endpoint.
The first contribution \(ja^2/h=|a|(j|a|/h)\) is a product of positive integers, forcing \(|a|=1\) and \(j=h\).

Now \(q\ge2\) and \(\varepsilon=-a\).
In \(E=D-Z-\varepsilon Z^{-1}\) the term of order \(X^{-h}\) cancels.
The expansion of \(Z^{-1}\) through \(X^{-(b-h)}\) needs only indices through \(b-2h\) of the inverse normalized series, hence gives integral coefficients.
A first surviving term \(cX^{-k}\) in that range keeps its coefficient on substitution of \(\psi\), since \(Z(\psi)=w^h\) exactly and \(\psi/w\to1\).
It would give \(1+(k/h)|c|^2>2\), so \(E=O(X^{h-b-1})\), also for the empty range \(q=2\).

The two powers \(z^l,(\varepsilon/z)^l\) have a sum satisfying the recurrence in v1 with initial values \(2,z+\varepsilon/z\).
This proves the identity for both signs without the small-measure assumption of that section.
The divided difference of \(T_q\) has total degree at most \(q-1\), so multiplying it by \(E\) gives \(O(X^{(q-1)h+h-b-1})=O(X^{-1})\).
Since \(Z^q=B\) and \(\varepsilon^q/B\) has zero polynomial part, \(B=T_q(D)\).
For \(\zeta^q=1\), \(\zeta\ne1\), the choice \(z^2=\varepsilon\zeta\) makes the two \(q\)-th powers equal and \(1-\varepsilon/z^2\ne0\).
Differentiation therefore produces a critical value \(2z^q\) of modulus two.
A preimage under the nonconstant \(D\) is a zero of \(B'\) with \(B\ne0\), hence a zero of \(U\) since \(G\mid B\).
This forces \(\tau\ge\log 2\), contradicting (1).
Thus \(B=D^q\), monicity fixes \(Z=D\), and the bounded polynomial \(H-D^{d/h}\) is constant.

### Equality and scope

The identity \(D(\psi)=w^h\) extends from infinity over the connected branch domain.
Each \(m_r\) is divisible by \(q\), so \(D(x_r(w))w^{m_r/q}\) is holomorphic with values in the finite set of \(q\)-th roots of unity and is constant there.
The exponent \(dm_r/b=(d/h)(m_r/q)\) is a positive integer.
The finite contributions sum to \(-d e^{-2sd/b}\) because their coefficients have modulus one and \(\sum_r m_r=b\).
The outer contribution is \(d e^{2sd/b}\), giving (4).
For a fixed \(B\), tests of equal degree differ by a bounded polynomial at infinity and distinct degrees give distinct nonzero indices on every branch.
Consequently the squared weights apply after collecting equal degrees and dropping constants.
For a single test the difference is positive for \(s>2\tau\) and tends to zero at \(s=0\) when \(\tau=0\), as for \(B=X^b\).
This leaves the question of arbitrarily small positive \(m(Q)\) in the exceptional family unresolved.

### Source scope

I found the cited local source evidence sufficient for the uses checked here.
I used Hun74, III.6.11 over the integers and the product convention of JT26, arXiv v1, §2 with multiplicities.
Den09, arXiv v1, §1 fixes natural logarithms and Haar probability.
The local deduction from Hay59, Part I, §1.2, (1.2) removes zero roots before applying the centered formula, retains \(\log|a|\) and allows integrable boundary zeros with zero correction.
For v3 I used the strict disk comparison of Sha23, Corollary 7.44 with the difference of the two parameter polynomials as perturbation.
I checked these interfaces against the local source records without reauditing the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v6 statement](../../claims/Yin_C_G1022_v6.md#statement) | I checked (1), the critical lift, (2), the degree and derivative hypotheses, and both conclusions (3) and (4). |
| [Finding](#finding) | [C1022 v6 series](../../claims/Yin_C_G1022_v6.md#series) | I checked (5) through (7), the integral truncation, the empty tail and the first coefficient divisibility. |
| [Finding](#finding) | [C1022 v6 area](../../claims/Yin_C_G1022_v6.md#area) | I checked (8), (9), the finite limit, the recurrence and the critical value contradiction proving (3). |
| [Finding](#finding) | [C1022 v6 equality](../../claims/Yin_C_G1022_v6.md#equality) | I checked the integer exponents, pole weights, finite combinations and limiting equality in (4). |
| [Finding](#finding) | [C1022 v5 exceptional lift](../../claims/Yin_C_G1022_v5.md#exception) | I checked the unit resultant, multiplicities and conversion from the lift measure to twice the measure of the monic resultant. |
| [Finding](#finding) | [C1022 v5 branch choices](../../claims/Yin_C_G1022_v5.md#checks) | I checked the exceptional case with numerator equal to the square of the denominator plus one and its limiting test. |
| [Finding](#finding) | [C1022 v5 polynomial area](../../claims/Yin_C_G1022_v5.md#area) | I checked (6) for arbitrary polynomial weights before the specialization in (7). |
| [Finding](#finding) | [C1022 v3 inverse branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked the local roots, continuation, fiber count, injectivity and disjointness for the pole orders in v6. |
| [Finding](#finding) | [C1022 v3 boundary](../../claims/Yin_C_G1022_v3.md#area) | I checked the full regular level and its positive orientation, including the inner curves. |
| [Finding](#finding) | [C1022 v1 recurrence](../../claims/Yin_C_G1022_v1.md#even) | I checked the identity in (13) for both signs and its differentiation away from the two branch points. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for the two monic rational factors of the primitive denominator. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product over roots with multiplicity and absolute invariance under exchange of the two arguments. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithmic integral with Haar probability. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all exterior roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center condition after monomial removal and the treatment of zeros on the unit circle. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict circle inequality and preservation of one simple root in the v3 continuation. |
