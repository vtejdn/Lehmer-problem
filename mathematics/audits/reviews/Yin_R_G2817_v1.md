---
author: Yin
---

# Independent review of the discriminant bound with arbitrary power degrees

<a id="finding"></a>
## Scope and conclusion

At 2026-12-30T02:38 UTC I found no mathematical gap in [C933 v233](../../claims/Yin_C_G0933_v233.md#statement), including (1) through (8).
I checked the entire candidate at SHA-256 `4F4E74AD13CA30ED97ECC5887BB9E13F961C887116509AEE1A4219D64D3FEF10`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development.
I reported my initial findings from the candidate before reading the cited arguments, their decisions, earlier findings and source evidence.
I received no development discussion or defense of the argument.

The conclusion holds with one pair of absolute constants for all monic irreducible integer unit polynomials of sufficiently small positive total logarithmic measure.
Neither reciprocity nor preservation of power degrees is needed.
The finite comparison (2) requires only the stated prime and relative degree restrictions in addition to the standing polynomial hypotheses.
For (3) the smallness condition concerns \(\mu/r\), even if \(\mu>\mu_0\).

### Translated cosets and the discriminants

A subgroup of order \(r\ge3\) contains an element \(h\) whose square differs from one.
Multiplication by \(h\) permutes each coset while scaling its first and second power sums by \(h\) and \(h^2\), so both sums vanish.
If the nonzero differences formed one coset, the omitted element \(z\) in the argument would satisfy \(z=r\) and \(z^2=-r\) in the field.
This contradicts \(0<r<r+1<p\).
Invariance under multiplication by the subgroup therefore gives at least \(2r+1\) differences including zero.
Two translates by elements of \(tH\) meet \(A\) in sets of the same size \(j\), with overlap at least \(2j-r\).
Translating back yields that lower bound for each distinct shift in \(t(H-H)\).
The total pair count \(r^2\) excludes even \(j=3r/4\), so the integer \(c\) in (2) works in every residue class of \(r\) modulo four.

For \(1<r<p\) the relative norm and \(\alpha^p\) allow a Bézout combination since \(\gcd(r,p)=1\).
The resulting twist \(\beta\) is a unit and generates \(K\) since \(\beta^p=\alpha^p\).
The twist is nontrivial since otherwise \(r=1\).
Extension of embeddings gives \(r\) images above each conjugate of \(\beta\) and hence \(m(U)=\mu/r\).
The extension \(K(\zeta)/K\) splits \(X^p-1\), and the action on the primitive root is faithful.
Composing a chosen embedding above each base image with this group gives exactly a multiplicative coset, proper when \(r<p-1\).

For different fibers \(M_{ij}(t)\) counts the intersection of \(A_j\) with \(A_i+t\).
Thus every added exponent is nonnegative, and unequal \(p\)-th powers exclude zero factors.
An automorphism taking \(\zeta\) to \(\zeta^w\) permutes the factors by \((i,j,t)\mapsto(\sigma(i),\sigma(j),wt)\) with the added exponents unchanged.
The additional product before taking moduli is a nonzero rational algebraic integer, so its modulus is at least one.
Completing the exponents leaves \(r-c\) copies at zero and \(c\) copies of the full product over \(t\).
The ordered pairs give exactly the discriminants of \(U\) and \(Q_p\) with these exponents.
Inside fibers, the unit condition cancels the radial factors and Galois invariance distributes the \(d(r-1)\) ordered quotients equally over the primitive roots.
Their product of distances from one contributes \(p^{d(r-1)/(p-1)}\).
Dividing the logarithm of (5) by \(d\) leaves the weights \(1-c/r,c/r\) on the two deficits of degree \(d/r\) and the correction \(g_p(r)\).

### Powers and weighted remainders

Each embedding of \(\mathbb Q(\alpha^a)\) has \(r_a\) extensions, so \(Q_a\) has degree \(d/r_a\) and measure \(a\mu/r_a\).
Integrality of both \(\alpha^a\) and its inverse preserves the unit condition.
The two successive power bases in C933 v197 have a nonzero integral change of basis determinant.
Separating the fibers after evaluation gives (10) there with its square multiplying \(\Delta(P)\).
Discarding that factor gives (6), and concavity on \([1,p]\) gives \(g_p(r)\ge0\), including equality at both endpoints.
Factoring any positive exponent into primes now gives monotonicity, also for repeated prime factors.
Evaluation of the remainder columns multiplies their row Gram determinant by \(\Delta(P)\).
The product of the squared row norms is at most \(s^d\exp(2(s-1)\mu)\), giving (7) and, at \(s=d\), \(E(P)\ge-2\mu\).

In the simultaneous bound \(m(Q_a)/\deg Q_a=a\mu/d\) separates the moduli.
The full powered list gives \(Q_p^{r_p}\equiv P\bmod p\) even with repetitions.
Evaluation at the roots of \(P\) gives \(\log|\operatorname{Res}(P,Q_p)|\ge d\log(p)/r_p\).
The successive monic product basis for \(d(k+W)\le N\) columns has an identity block at \(P^k\) and multiplication blocks at the simple later moduli.
Squaring the determinant and bounding the Gram volume by the product of block volumes gives the lower term \(2kW\log y\) after division by \(d\).
The columns indexed by \(i+pj\) for \(0\le i<r_p,\ 0\le j<N\) are distinct within length \(pN\) and contain the \(r_p\) copies of the powered remainder matrix after the basis change.
This gives precisely \(B_{pN}(P)/r_p\) as an upper cost.

For \(u=k^2\) the shift determinant has \(n=dk^2\) columns and the group count is \(\ell=dk\).
In the Fourier expansion the factorial divisor and the bound on total angular span give
\[
 \log D_N(P^k)-k^2\log D_{d+\ell}(P)
 \le n\big(k\log(1+1/k)+(k-1)\log(2\pi)-\log k+1\big).
\]
Indeed a point survives sampling with probability \(1/k\) and a pair across groups with probability \(1/k^2\).
The bound after division by \(d\) is \(O(k^3)\) uniformly in the degree.
For fixed \(w>0\), the choice \(\epsilon^2<w\) supplies weight exceeding \(k^2\) and the first partial sum reaching \(k^2/2\) overshoots by at most one.
Since \(\log(pN/d)=O(T)\), the logarithmic and sampling errors divided by \(kWT\) are \(O(1/k+1/T)\).
The two radial errors in the same units are \(O(1/(xT))\) and at most \(8(1+k)x^{-1/3}\), respectively.
The latter is eventually below \(1/4\), while \(2\log y/T\ge4/3\).
Using \(k^2+W\le3W\) proves (8) uniformly for \(0<\mu\le2/x\).

### Induction and coverage of the prime interval

The modulus-one estimate with error exponent two gives \(\pi(2y)-\pi(y)\sim y/\log y\sim(3/2)x^{2/3}\).
Fixing \(w=1/(2R)\) before choosing \(C\) and then \(\mu_0\) avoids any dependence on the degree.
Degree one gives only measure zero.
A full fiber \(r_p=p\) decreases degree at unchanged measure.
For \(512\le r<p-1\) in the interval the induction hypothesis applies to \(U\) at \(rx\) and the unconditional lower bound applies to \(Q_p\).
The retained coefficient is at least \(1/4\), so \(r^{1/3}\ge8\) more than compensates for the loss \(2p\mu/r\le4x^{-1/3}T\) for sufficiently large \(x\).
This use of (2) avoids assuming (3) in the induction.

If at least half the primes in the interval have \(r_p<R\), their total weight is at least \(\lvert\mathcal P\rvert/(2R)\), enough for (8).
Otherwise more than half have \(r_p=p-1\).
The absence of any \(r_p=p\) excludes a pure substitution, since a prime divisor of its exponent would give all \(p\) twists.
For the squarefree product \(a\) of the selected primes, taking the other powers preserves the distinct twists of a given prime.
The tower law gives \(r_a\ge\prod_{p\mid a}(p-1)\) and the prime count gives \(\log(a/r_a)=O(1/\log y)\).
I checked the exclusion of a quotient of order divisible by \(p^2\) in C933 v197.
An automorphism realizing a nontrivial \(p\)-twist acts nontrivially on the \(p\)-th roots of unity, since fixing them would give a full fiber.
If a quotient \(\eta\) has order divisible by \(p^j\) with \(j\ge2\), the action of this automorphism \(\sigma\) on the \(p\)-part has exponent different from one modulo \(p\).
Hence \(\sigma\eta/\eta\) retains the full \(p\)-part of the order, even after multiplication by a \(p\)-th root of unity and application of an inverse automorphism in the commutator formula.
The commutator fixes the roots of unity, so iteration would give every \(p\)-twist.
This excludes a collision after taking the power \(a\), which would require a quotient of order dividing \(ap\) but not \(a\).
Thus \(Q_a\) contributes one per selected prime and has positive measure at most \(2/x\).
Applying (8) with the original \(x\) and then monotonicity finishes (1).
Applying (1) to \(U\) under its own smallness hypothesis and (7) to \(Q_p\) now gives (3).

### Inputs and limits

I checked the adopted decisions and relevant independent findings for C933 v197, C345 v726 and C933 v230.
The mathematical bodies of v197 and v230 through the last sentence before assessment, with one final newline, match the hashes in R2458 and R2811.
The earlier bound at twice the degree gives a logarithmic lower bound for the deficit by (7), and v230 (4) includes preservation of power degrees among its hypotheses.
These comparisons require no use of the record estimates in the induction.
When all powers preserve degree, (8) itself gives the same lower bound as (1).
I checked the mathematical comparisons in the origin, leaving personal attribution, strategy history and authorization outside the review.

I found no missing substantive source input.
I used the retained inspections for Deninger's total logarithmic measure, the monic resultant convention and Kedlaya's spring 2007 Theorem 4 on page 3 at statement depth.
I did not recheck original source proofs, the unrelated sieve and minor applications in v197 or the integral lift estimates in v230.
The integer discriminant gives \(E(P)\le\log d\), so the argument leaves a degree-independent positive lower bound for the measure open.
This finding concerns the intermediate Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v233.md#origin) | Earlier logarithmic bound, degree preservation and simultaneous removal as mathematical comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v233.md#statement) | All irreducible units in (1), every positive power, finite (2) and the separate range of (3). |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0933_v233.md#cosets) | All proper subgroups of order at least three, both cosets, all nonzero shifts and strictness in (4). |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0933_v233.md#completion) | Twist, embeddings, integer product, ordered pairs, normalization in (5) and (2). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0933_v233.md#powers) | All prime relative degrees, arbitrary composite powers and all lengths in (6) and (7). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v233.md#weights) | Every fixed positive weight threshold, independent auxiliary parameter and uniformity in degree in (8). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0933_v233.md#induction) | Absolute constants, all prime cases, original interval after powering, (1), (3) and the remaining degree dependence. |
| [Finding](#finding) | [C933 v197 statement](../../claims/Yin_C_G0933_v197.md#statement) | Definition of the remainder determinant and the earlier uniform lower bound at twice the degree. |
| [Finding](#finding) | [C933 v197 powers](../../claims/Yin_C_G0933_v197.md#powers) | All power degrees, measures, distinct moduli and selected columns in (2). |
| [Finding](#finding) | [C933 v197 arithmetic](../../claims/Yin_C_G0933_v197.md#arithmetic) | Weighted resultant and stacked remainder inequalities (3) and (4). |
| [Finding](#finding) | [C933 v197 lengths](../../claims/Yin_C_G0933_v197.md#lengths) | Sampling estimate (5) with the square of the multiplicity as the chosen multiple. |
| [Finding](#finding) | [C933 v197 fibers](../../claims/Yin_C_G0933_v197.md#fibers) | Evaluation Gram identity, determinant (10) and the within-fiber product. |
| [Finding](#finding) | [C933 v197 removal](../../claims/Yin_C_G0933_v197.md#stripping) | Pure substitutions, exclusion of higher torsion, product estimate (11) and distinct powers after removal. |
| [Finding](#finding) | [C345 v726](../../claims/Yin_C_G0345_v726.md#primes) | Relative norm over the rational base for a prime with nontrivial relative degree less than the prime. |
| [Finding](#finding) | [C933 v230 records](../../claims/Yin_C_G0933_v230.md#records) | Degree preservation and discriminant term of (4) for comparison only. |
| [Finding](#finding) | [C933 v230 estimates](../../claims/Yin_C_G0933_v230.md#asymptotics) | Use of the record parameters in the degree estimate of (4) only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full-list congruence (3) at base exponent one. |
| [Finding](#finding) | [C933 v178 shifts](../../claims/Yin_C_G0933_v178.md#inputs) | Monic remainder and shift determinants with repeated roots. |
| [Finding](#finding) | [C933 v178 moduli](../../claims/Yin_C_G0933_v178.md#powers) | Triangular basis for (5) allowing different degrees of the simple later moduli. |
| [Finding](#finding) | [C933 v178 sampling](../../claims/Yin_C_G0933_v178.md#sample) | Fourier expansion, group sampling and factorial estimate before length specialization. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum with multiplicities and unit-circle zeros. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute monic resultant by evaluation. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one at both endpoints of the prime interval. |
| [Finding](#finding) | [R2458](Yin_R_G2458_v1.md#finding) | Independent coverage of the selected power, remainder, sampling and removal arguments in v197. |
| [Finding](#finding) | [R562 v866](Yin_R_G0562_v866.md#finding) | Independent coverage of the relative norm in C345 v726. |
| [Finding](#finding) | [R2811](Yin_R_G2811_v1.md#finding) | Independent coverage of the assumptions and degree estimate of v230 (4). |
