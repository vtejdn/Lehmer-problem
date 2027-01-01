---
author: Yin
---

# Products of leading Laurent coefficients at fixed independent points

## Finding

I found no mathematical gap in the full argument of C1028 v23, including (1) through (5), the interpolation conclusion (12) and the limitation in degree three.
This finding covers the working file with SHA-256 `CB330FDC47DFAA96BE0EDC35FA089D0E3AB3D4D6D39881C8D3AFB47BC21CE6FD`.
I performed this independent review for Sheng Yin in a fresh isolated agent context at `2027-01-01T19:28` UTC.
I had no role in developing the proof.
I first read the fixed candidate and the relevant mathematical arguments of its cited inputs with assessment histories withheld.
I formed my initial findings before checking the selected input decisions, source inspections and relevant passages of earlier input reviews.
I received no proposer discussion or defense.
The finding concerns this intermediate claim only.

### Heights and separation over a fixed field

For a prime of ramification index $e$ and residue degree $f$ over $p$, the logarithm in the candidate is $-f\operatorname{ord}_v(x)\log p$.
This is the logarithm extending the rational convention multiplied by $ef$.
The relative local degrees sum to the extension degree above each prime, and the same multiplicity counts extensions of each complex embedding.
Division by the absolute degree therefore preserves the heights under extension.
The norm identity gives the product formula, so projective scaling is free and the normalized sum of absolute logarithms is $2h(x)$ for $x\ne0$.
In particular a ratio of two nonzero coordinates has height bounded by the height of the list.

The logarithmic matrix used for (6) records every nonzero contribution for every monomial.
Rounding multiples of a nonzero real kernel vector would give unbounded integer vectors with bounded image.
Independence separates the monomials, and the primitive polynomial formula bounds all coefficients at bounded height and degree, including the leading coefficient.
This contradiction gives real injectivity and hence the uniform lower bound by compactness.
The same finiteness argument applied to powers gives positive height for each nontorsion point.

For (8) the field is fixed as $K_0=\mathbb Q(\gamma_1,\ldots,\gamma_t)$.
A putative unbounded diameter divided by $J_0=1+h_{\rm pr}(a)$ allows one subsequence for all finitely many pairs, with each normalized distance bounded or tending to infinity.
The bounded pairs define classes by the triangle inequality, and at least two classes occur.
After division by a single original coefficient, each shifted summand within a class has height $O(J_0)$ by the coordinate ratio bound and the upper bound for monomial heights.
The bounded number of additions preserves that estimate.
Minimality excludes a zero class sum and excludes every vanishing subsum among the remaining classes after division by the negative reference term.

For each remaining class $A$, the outside sum of absolute logarithms is at most $2h(a'_A/a'_{A_0})=O(J_0)$ since the powers are units there.
By (6) and the reverse height inequality, $h(y_A)/J_0$ tends to infinity for every such $A$.
A single remaining term would equal one.
For $m\ge2$ remaining terms, one fixed $0<\delta<1/(m(m+1))$ works eventually for every coordinate separately.
The field, places and number of terms are now fixed, so finiteness in Xiao's Lemma 2.11 contradicts divergence since $J_0\ge1$.
Dependence of the intermediate bounds on the chosen subsequence is harmless in this contradiction.

### Coefficients and vanishing orders

In a finite Galois extension containing the data, every conjugate row fixing $K_0$ annihilates the same monomial column.
Restriction to the pivot columns is an isomorphism on their span, so the unique rows mapping to the standard basis are fixed over $K_0$.
Their entries come from one list of signed maximal minors with a common denominator.
The determinant expansion costs $r!$ at infinity and no extra factor at finite primes, hence each normalized row has height at most $r h_{\rm pr}(a)+\log(r!)$.
On removing zero entries and partitioning each row into minimal vanishing sums, restriction to any graph component still annihilates the column for every normalized row.
Linearity gives the same for the original row, whose nonzero entries and minimality force connectedness.
A path of at most $l-1$ edges proves the claimed bound with constants independent of the coefficient field.

At a nonzero point the Euler operator is $(1+t)d/dt$, so the first nonzero derivative of a row of order $i$ gives $i!$ times its leading coefficient.
The Vandermonde matrix on occupied exponents is invertible even for negative exponents, giving $i$ strictly below the number of terms.
The choice $T_0=D_0(1+J)$ works uniformly since $\log(1+J)\le J$ and $\log(1+kD_0)=o(D_0)$.
At each order below $i$, expansion about the block minima kills the lower powers separately by induction, leaving a zero total offset sum.
After dropping zero multipliers its coefficient height is at most $J+k\log(1+kT_0)$, since the multipliers are integers.
Every minimal vanishing sublist lies within one block by the strict gap inequality.
An empty sum already vanishes in every block, and at order zero all multipliers equal one.
The same expansion at order $i$ leaves exactly (9).
For a pair with at most $k$ terms in total, the factors $j_0!$ on the numerator and $i!$ on the denominator give the leading quotient with the cost in (10), including common zeros and poles.

### Products and bounded torus height

Keeping coincident terms labelled in (11) preserves both Cartesian expansions.
Each local coefficient maximum is bounded by the product of the pair maxima times the maximum for $(1,c_*)$, so the joint height is $O(D_*)$.
A minimal sublist crossing a coordinate gap would violate (8).
Each Cartesian block therefore satisfies the identity, even when its terms occur on only one side.
Summing over the other blocks and dividing by the nonzero full values gives $A_{i,I}(\alpha_i)=y_i B_{i,I}(\alpha_i)$.
At least one restricted denominator is nonzero.
A common monomial shift leaves the ratio unchanged and confines the exponents to $[0,kC_*D_*]$.
Local evaluation then costs at most $kC_*D_*h(\alpha_i)+\log k$ after averaging, proving (1).
For a dependence vector with a nonzero entry the proposed monomials have product height zero and one height growing linearly in $N$, with two terms per pair and joint coefficient height zero.

I checked C904 v284 in the one-variable scope of (2).
A common shift clears Laurent powers, and the analytic denominator bounds the two divided series in the disk at each embedding, with total squared coefficient mass at most two.
On the first independent rows the division is triangular with diagonal $e^{-L_\sigma}$.
For rank $p$ this gives the same factor $e^{-pL_\sigma}$ on every maximal minor.
The finite determinant bounds and product formula give the lower bound $-pT(F,G)$ for the mean logarithm of a fixed nonzero scaled minor.
The translate construction on the averaged mass captures disjoint sets of mass greater than $\epsilon$ at most $d_0$ times and yields $2|S|\le N(H)$.
Full rank $p=2|S|$ would leave at least $p/4$ retained rows of mean squared norm at most $\epsilon$.
The resulting mean log determinant per row is at most $\frac18\log\epsilon+\frac12\log 2<-(H+1)$, a contradiction.
The cofactor relation thus gives two nonzero rows over the same field with at most $N(H)$ terms and joint height at most $N(H)(H+1)$.
Equality of the rational functions preserves the leading Laurent coefficient even with common factors.
Taking the maximum over the finitely many possible term counts proves (2).

### The field of the scalar

A finite normal closure containing the points, coefficients, $E$, $c$ and $\beta$ suffices for the conjugations.
The heights are invariant under conjugation and interchange of the two rows.
Formal Laurent expansion commutes with conjugation, and inversion negates the order and reciprocates the leading value.
For two automorphisms fixing $E$ with independent images of $\alpha$, the product of the two leading values is $\rho(\beta)/\rho'(\beta)$ of height at most $2h(\beta)$.
The first value has height at least $h(c)-h(\beta)$.
Applying (1) and (2) gives (4) and (5), with uniform constants over $E$ by taking a maximum over the finitely many independent ordered pairs of conjugates of the fixed point.

If every pair is dependent, a torsion relation with $\alpha$ for each image has both exponents nonzero.
Equality of the two positive heights forces equal absolute exponents.
A common multiple $l$ of the resulting root of unity orders makes every image of $\alpha^l$ equal to $\alpha^l$ or its inverse.
Thus for $z=\alpha^{lN}$ the sum $c_N=z+z^{-1}$ lies in $E$ and is nonzero since otherwise $z^2=-1$.
At every place the larger summand in modulus is at most $\max(1,|c_N|)$ with an extra factor of two at infinity, since the smaller modulus is at most one.
The sum of the weighted logarithms of the larger moduli is $2h(z)$.
This gives $h(c_N)\ge 2lNh(\alpha)-\log 2$ with $\beta=1$, three terms, coefficient height zero and $T\le\log 2$.
The same example defeats each claimed universal bound for that field.

### Records, interpolation and the restriction to fixed points

Over $\mathbb Q$ the two possible images of $\alpha^l$ contradict preservation of degree $d>2$.
For the strict records in C933 v35 below $\log 2$, the leading and constant coefficients have modulus one after exclusion of a removable zero root, and a proper factorization would give a lower-degree positive competitor.
If $L=\mathbb Q(\alpha^n)$ were proper in $K=\mathbb Q(\alpha)$, the extensions of any embedding of $L$ would give equal moduli on $\alpha$.
For $\gamma=\mathrm N_{K/L}\alpha$ this gives $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease since $\gamma$ is a unit of lower degree and positive measure.
This verifies the application on each such fixed record of degree above two.

For any eligible unit, the finite ring $\mathbb Z[\alpha]/M\mathbb Z[\alpha]$ supplies an admissible $L$, and the prescribed value of $B$ is a nonzero algebraic integer.
Substitution at $\alpha(1+t)$ gives $G=t(\alpha^L-1+O(t))$, so the leading coefficient of $B/G$ at its simple pole is $1/M$.
The finite maxima are one by integrality and the unit constant term of $G$.
Factoring out $G$ in the circle maximum works almost everywhere and the logarithmic singularities are integrable.
Jensen's formula gives zero for the cyclotomic factor and $\log^+|\sigma\alpha|^{-1}$ for the linear factor with its leading coefficient included.
The unit condition makes the embedding average $h(\alpha^{-1})=h(\alpha)$.
Hence $T(B,G)=J(B)+h(\alpha)$.

Along a bounded subsequence of the infima one could choose each cost at most its infimum plus one, giving one fixed height ceiling for (5) with $E=\mathbb Q$ and $\beta=1$.
This contradicts $h(1/M)=\log M$ even when $L$, the coefficient field and the representative all vary.
Rearranging (4) gives the stated lower bound for each presentation of fixed term count.
For the cubic $P=X^3-NX+1$ with $N\ge3$, the signs at $-1,0,1$ and at infinity separate three real roots, and neither possible rational root works.
Equality of two root moduli would force opposite roots and hence a zero third root by the trace.
Every positive power thus retains degree three.
The Laurent polynomial $X^2+X^{-1}$ takes the value $N$ with $T\le\log 2$ and coefficient height zero.
The bound $N\le3\exp m(P)$ confirms unbounded total measure in these examples.
The argument supplies no uniform estimate along varying small-measure records and gives no verdict on the unrestricted gap.

### Source scope

I accept the recorded statements and normalizations at the passages bound below.
In particular I used Xiao's arXiv v3 Lemma 2.11 at statement level and the finite splitting field and fixed field statements in Mil22.
The circle convention comes from Den09 and the root formula follows from the centered Jensen formula in Hay59, including the boundary terms.
I checked the local deductions and their hypotheses against the retained evidence.
I found no missing source input for these uses.
I did not re-audit the original external proofs or rely on the degree-dependent estimates in earlier versions of C1028.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v23 origin](../../claims/Yin_C_G1028_v23.md#origin) | I checked the distinction between the fixed points here and the earlier estimate for a varying point. |
| [Finding](#finding) | [C1028 v23 statement](../../claims/Yin_C_G1028_v23.md#statement) | I checked the definitions, (1) through (5), both converses and all parameter dependencies. |
| [Finding](#finding) | [C1028 v23 heights](../../claims/Yin_C_G1028_v23.md#heights) | I checked projective ratios, finiteness and real injectivity in (6). |
| [Finding](#finding) | [C1028 v23 relations](../../claims/Yin_C_G1028_v23.md#relations) | I checked the subsequence, nonvanishing class sums and each almost-unit inequality in (7) and (8). |
| [Finding](#finding) | [C1028 v23 descent](../../claims/Yin_C_G1028_v23.md#descent) | I checked fixed pivot rows, minor heights and connectivity for arbitrary coefficient fields. |
| [Finding](#finding) | [C1028 v23 derivatives](../../claims/Yin_C_G1028_v23.md#derivatives) | I checked all vanishing orders, the offset induction and the factorials in (9) and (10). |
| [Finding](#finding) | [C1028 v23 product](../../claims/Yin_C_G1028_v23.md#product) | I checked the labelled expansion in (11), block restriction, local evaluation, dependence and (2). |
| [Finding](#finding) | [C1028 v23 field](../../claims/Yin_C_G1028_v23.md#field) | I checked sufficiency uniformly over fields, the common counterexample to (4) and (5) and the rational specialization. |
| [Finding](#finding) | [C1028 v23 application](../../claims/Yin_C_G1028_v23.md#application) | I checked the pole, the exact height identity, the unrestricted infimum in (12) and the coefficient bound. |
| [Finding](#finding) | [C1028 v23 limitations](../../claims/Yin_C_G1028_v23.md#limit) | I checked the cubic family, degree preservation and the total measure limitation. |
| [Finding](#finding) | [G0002 v1](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the original question and the normalization of total logarithmic measure solely for scope. |
| [Finding](#finding) | [C1028 v22 statement](../../claims/Yin_C_G1028_v22.md#statement) | I compared the earlier rational scalar and small-measure hypotheses for context. |
| [Finding](#finding) | [Smy08 U001 height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial formula, degree divisor and finite contribution in arXiv v2, Sections 1–4. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, relative local weights, field extension and pair height conventions. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding count and ideal norm identity (16) underlying the finite weights. |
| [Finding](#finding) | [BGH21 U001 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders and the local degree conversion in Section 2, page 4. |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | I checked the joint maxima and scaling convention in (1). |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | I checked the leading coefficient argument in its one-variable use. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) through (3) for nonzero Laurent pairs over any number field with common factors allowed. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked analytic division and the upper and lower bounds on the same algebraic minors. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the common finite set, determinant contradiction and cofactor presentation with bounded joint height. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the simultaneous monomial shift clearing negative exponents in one variable. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked Poisson majorization and the squared coefficient estimate used at complex embeddings. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the mass bound, box growth and translate count giving the required size of the support. |
| [Finding](#finding) | [C345 v436 small coefficients](../../claims/Yin_C_G0345_v436.md#small-coefficients) | I compared the coordinatewise almost-unit argument and checked the new use of varying exponent vectors directly. |
| [Finding](#finding) | [Xia24 edition](../literature/Xia24/readme.md#edition) | I checked the arXiv v3 identification and page numbering for Lemma 2.11. |
| [Finding](#finding) | [Xia24 U001 almost](../literature/Xia24/Yin_U001.md#almost) | I checked the normalization in Definition 1.2 and Sections 2.1 and 2.2 for single coordinates. |
| [Finding](#finding) | [Xia24 U001 subspace and unit equations](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | I checked the statement of Lemma 2.11 on page 11, including the Cartesian hypothesis, strict threshold and nondegeneracy. |
| [Finding](#finding) | [Mil22 finite splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the Galois action, fixed field and conjugate orbit statements in Chapters 2 and 3 of the 2022 book. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the maximal minor bound (5) and pivot normalization before restriction to the subgroup fixing the points. |
| [Finding](#finding) | [C1028 v20 descent](../../claims/Yin_C_G1028_v20.md#descent) | I checked the fixed subgroup argument and the height cost of the basis change. |
| [Finding](#finding) | [C1028 v20 derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I compared the first nonzero Euler derivative and the block induction with the new gap estimate. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), the unit condition and preservation of degree for every positive power. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm and embedding multiplicities in (17) through (19) as used for strict records. |
| [Finding](#finding) | [C1036 v9 statement](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable root formula, with leading coefficient and multiplicities. |
| [Finding](#finding) | [Den09 U001 mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and integrability in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for Laurent shifts and zeros on the circle. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary terms in the TIFR edition, Part I, pages 3–4. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | I compared the finite and archimedean normalization checks for C904 v313. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I compared the analytic denominator, common translates and minor estimates for C904 v284. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the strict record and norm descent checks for C933 v35. |
| [Finding](#finding) | [R3404 v1](Yin_R_G3404_v1.md#finding) | I compared the leading coefficient and multiplicity calculation for C1036 v9. |
| [Finding](#finding) | [R3405 v1](Yin_R_G3405_v1.md#finding) | I compared the attribution and boundary zero checks for the same root formula. |
