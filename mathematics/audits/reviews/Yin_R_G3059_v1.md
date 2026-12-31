---
author: Yin
---

# Independent review of integral normalized derivatives near the interval from zero to four

## Finding

At 2026-12-31T06:12 UTC I independently reviewed the entire working version of [C1011 v5](../../claims/Yin_C_G1011_v5.md#statement) for Sheng Yin.
The SHA-256 of the complete file was `A2529075560B0861918EA3F178EE1D35A9E25D67DC642D1A178F4BA0A9C4D325`.
I was a separate Codex agent in a fresh context and took no part in developing the proof.
The assignment supplied the research scope and earlier adoption metadata, with no prior finding on this candidate.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories excluded.
I then checked the relevant fixed input decisions, local source evidence and the cited construction context.
I used no proposer discussion, defense or earlier review verdict to establish a step.

**Mathematical finding.**
I found no gap in the stated fixed-order conclusions, the varying-order identity in its specified range or the boundary example.
The argument requires integrality of the whole normalized derivative and an upper bound on the input roots approaching four for the confinement conclusion.

### Normalization and the second coefficient

In dimension \(n\), the first multiplicative input has signed coefficients \(\binom d j\) for \(0\le j\le d\) and zero thereafter.
For those indices \(d!(n-j)!/(n!(d-j)!)=\binom d j/\binom n j\), so the output is \(X^k F\) with \(F\) monic of degree \(d\).
This calculation survives extra zero roots of \(Q\), including \(Q=X^n\).
Every differentiation starts in degree at least two, so the closed convex hull bound keeps the final roots in the original real interval even with repetitions.
Each root \(y\) of \(F\) gives a monic quadratic with constant term one and root sum \(y-2\).
At \(y=0,4\) there is a double unit root, and for \(y>4\) exactly one root contributes \(\operatorname{arcosh}((y-2)/2)\) to the natural logarithmic measure.
The lift has leading coefficient one and center value one, so centered Jensen at radius one gives (2) with multiplicities and no degree division.
The removed zeros contribute only roots at \(-1\).

For \(2\le k\le n-2\) both second coefficients exist, including when \(d=2\).
The average over distinct labels gives \(A=\mu^2-V/(n-1)\) even if some root values coincide.
I obtain \(b=k\mu\), \(U=n(n-1)A\) and \(U-W=k(2n-k-1)A\).
Since \((2n+k-1)(2n-k-1)=4n(n-1)-(k^2-1)\), the right side of (1) reduces to \(k^2(k^2-1)(\mu^2-A)\).
This checks the sign and factor of the variance.
Integrality follows from the coefficients, and strict positivity is equivalent to having at least two distinct root values because all the roots are real.
For fixed \(k\ge2\) the range holds eventually and \(V\le25\) on the eventual interval \([0,5]\), forcing the integer to vanish.
The common root is rational by the first coefficient and integral by its integral \(n\)-th power.
The shrinking upper excess then leaves precisely the allowed values from zero to four.

### Traces and the separation of factors

For \(k=1\) set \(u=X^{-1}\).
The series \(u^nQ(1/u)\) is a unit in \(\mathbb Z[[u]]\) with constant term one.
Dividing \(u^nF(1/u)\) by it gives the coefficient \(n^{-1}\sum_i x_i^r\) at \(u^{r+1}\) for every \(r\ge0\) by the logarithmic derivative, counting every repeated label.
The constant moment is one even in the presence of zeros.
The recurrence gives integral polynomials \(C_h(X-2)\) and the two lifted powers for each label, so \(T_h\) is integral for every integer \(h\ge0\), including indices chosen after seeing \(Q\).
In particular \(T_0=2\) because the denominator is \(n\).

Clearing denominators in each rational factor and removing its content gives primitive integer factors with positive leading coefficients.
Their product is primitive, so the scalar relating it to the primitive monic \(Q\) is one and every leading coefficient is one.
The coefficient bounds for degrees at most 100 give a single finite list on \([0,5]\).
Every member with a root above four has a fixed positive excess, so the whole offending sublist disappears eventually.
For each remaining lift the coefficients of the polynomials of positive powers are integral symmetric expressions in its roots and bounded independently of the power.
Every lifted root is nonzero and its powers range over the finite union of these root sets.
Two equal powers therefore give a finite order, also for repeated endpoint roots.
A common multiple \(P\) works across the surviving list, with \(P=1\) available for the empty list.
Arbitrary multiplicities and the factor \(1/n\) preserve that period within each polynomial, which suffices for cancellation.

### Uniform bounds on the two intervals

For each copy of an irreducible factor of degree \(q>100\), separability and symmetry give a positive integral discriminant.
If \(r\) roots lie in an interval of length \(0<\delta<1\), the close unordered pairs contribute at most \(\delta^{r(r-1)}\) and the remaining product is at most \(5^{q(q-1)}\).
Taking logarithms gives (4) using \(r-1\le\sqrt{r(r-1)}\) for \(r\ge1\), with \(r=0\) automatic.
For fixed \(i\), a chord of length at most \(\eta\) puts \(x_l\) in the interval of length \(4\eta\) centered at \(x_i\).
Summing (4) over copies uses their full degrees, including any exterior conjugates, with total at most \(n\).
This counts the diagonal, coincident labels in different copies and close pairs from different factors.

In the expansion of \(|B_{s+j}|^2\), the initial phase \((w_i\overline{w_l})^s\) has modulus one for each pair.
Outside the close pairs the geometric average is bounded by \(2/(L\eta)\) at every start.
After division by \(n^2\), the close pairs cost at most \(1/101+\sqrt{\log 5/\log(1/(4\eta))}\).
With \(\eta=L^{-1/2}\) and \(L>16\), both error terms tend to zero independently of the polynomial and start.
Passing to \(H=2\operatorname{Re}B\) costs at most a factor four in the mean square.

On any exceptional subsequence the fixed period and \(L=\lfloor\epsilon^{-1/2}\rfloor\) give \((P+L)\epsilon\to0\).
For each polynomial the positive exterior exponent ensures a crossing at a finite multiple \(t\) of \(P\).
The previous multiple lies below the threshold even if \(t=P\).
From the exponential bound and \(E_0\le2\), for \(0\le j<L\) I obtain
\[
 -2(e^{L\epsilon}-1)
 \le E_{t+j}-E_j-\tfrac12
 \le \tfrac52(e^{(P+L)\epsilon}-1).
\]
Thus the error is uniform with no upper bound required on \(t\).
After periodic cancellation, distance to the integers forces \(|H_{t+j}-H_j|\ge1/2-o(1)\) for every such \(j\).
The two mean squares at starts \(t\) and zero give an upper bound \(16/101+o(1)\) for the mean square of the difference, strictly below the required \(1/4-o(1)\) eventually.
This excludes the exceptional subsequence and proves the first derivative assertion.

### Boundary example and limits

For every root \(x\) of \(Q_n\), the equation \(z^2-(x-2)z+1=0\) gives a nonzero \(z\) satisfying \((z^n-1)^2=0\).
Thus \(x=2+2\operatorname{Re}z\) belongs to \([0,4]\), and \(z=1\) gives the maximum four.
The doubled roots of unity yield \(T_h=2\) exactly at multiples of \(n\) and zero elsewhere.
The constant one and the monic shifted trace polynomials of positive degrees form a triangular integral basis.
Consequently all normalized moments are integral, and multiplying their series by \(Q_n\) recovers the integral polynomial \(Q_n'/n\).
This verifies the distinction between fixed positive times and \(h=n\).

**Source finding.**
I found the cited local evidence adequate for the definitions, attributions and theorem applications listed below.
I used the recorded source inspections and did not independently audit the original source proofs.
In particular the Mil22 inputs are accepted at statement scope, and the finite powers argument establishes the required Kronecker implication locally.
The fixed Claim passages supply only the identities and estimates checked here.
This finding gives no confinement conclusion for unbounded order, no exclusion for an integral factor extracted from a rational derivative and no verdict on the unrestricted Lehmer contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1011_v5.md#origin) | I checked the specialization to zero and one as the first input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v5.md#statement) | I checked the hypotheses, fixed-order quantifiers, total measure, and the range and equality case of (1). |
| [Finding](#finding) | [Derivative and lift](../../claims/Yin_C_G1011_v5.md#lift) | I checked the normalization, repeated roots, confinement under differentiation and formula (2). |
| [Finding](#finding) | [Variance](../../claims/Yin_C_G1011_v5.md#variance) | I checked the coefficient elimination, integrality, eventual vanishing and scalar classification. |
| [Finding](#finding) | [Traces](../../claims/Yin_C_G1011_v5.md#traces) | I checked division to every order, multiplicities and the normalization in (3). |
| [Finding](#finding) | [Common period](../../claims/Yin_C_G1011_v5.md#period) | I checked the finite list, removal of exterior factors and common period independent of degree. |
| [Finding](#finding) | [Moving intervals](../../claims/Yin_C_G1011_v5.md#intervals) | I checked (4), the pair count over all copies and the uniform estimate (5). |
| [Finding](#finding) | [Shift](../../claims/Yin_C_G1011_v5.md#shift) | I checked the first crossing, the uniform half-unit difference and the two mean square bounds. |
| [Finding](#finding) | [Boundary example](../../claims/Yin_C_G1011_v5.md#example) | I checked the full trace sequence and the converse argument for derivative integrality. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1011_v5.md#limits) | I checked the stated restrictions on order, root bounds and integrality. |
| [Finding](#finding) | [Distinct labels](../../claims/Yin_C_G1003_v3.md#moments) | I checked the ordered distinct-label mean with the normalization \(V=n^{-1}\sum_i(x_i-\mu)^2\). |
| [Finding](#finding) | [Formal division](../../claims/Yin_C_G1003_v3.md#interlace) | I checked the formal quotient argument with numerator \(Q'/n\) and monic denominator \(Q\). |
| [Finding](#finding) | [Trace recurrence](../../claims/Yin_C_G0345_v952.md#statement) | I checked the recurrence, initial values and the identity on reciprocal pairs after translation by two. |
| [Finding](#finding) | [Finite powers](../../claims/Yin_C_G1003_v5.md#catalogue) | I checked finiteness of the powered root sets at fixed degree with multiplicities. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G1003_v2.md#integer) | I checked the single-factor interval estimate with distance bound five. |
| [Finding](#finding) | [MSS15 v2](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked Definition 1.4, page 3, equation (4), in dimension \(n\) with ordinary signed coefficients. |
| [Finding](#finding) | [Hou16](../literature/Hou16/Yin_U001.md#hou16-u001) | I used the closed convex hull statement on slides 25–26 for each nonconstant differentiated input. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of Section 1, pages 1–2. |
| [Finding](#finding) | [One-variable formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum with the leading coefficient retained. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) in Part I, Section 1.2, pages 3–4, including boundary zeros and the positive interior correction. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I used Lemma III.6.11, pages 162–163, for primitive products over the integers. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the attribution on page 322 with products and repeated cyclotomic factors allowed. |
| [Finding](#finding) | [Mil22 on symmetry](../literature/Mil22/readme.md#symmetric) | I applied Theorem 5.36, Kea Books page 100, over the integers to powered elementary symmetric functions and the product of squared differences. |
| [Finding](#finding) | [Mil22 on separability](../literature/Mil22/readme.md#finite-splitting-field) | I used Proposition 2.24, Kea Books page 37, for irreducible factors over the rationals. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited individual decision solely to identify the research context. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure normalization and restricted family with the unrestricted question. |
| [Finding](#finding) | [Multiplicative test](../../strategies/Yin_S_G0075.md#mechanism) | I checked the construction context and the effect of retaining any additional zero roots in \(F\). |
