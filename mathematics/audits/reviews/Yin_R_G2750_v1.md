---
author: Yin
---

# Independent review of two peaks and one shift for integer columns

<a id="finding"></a>
## The finite windows and the two return laws

At 2026-12-29T20:41 UTC I found the full statement and proof of [C987 v2](../../claims/Yin_C_G0987_v2.md#statement) mathematically valid at SHA-256 `68783E906359FDEE98B2C961AF7EACB60CF1F7152EC04B5E45FFF2704EA1CDED`.
I worked as an isolated Codex reviewer for Sheng Yin without a role in proof development or repair.
I formed and reported my initial findings from the supplied mathematical text and the definitions and estimates of C987 v1 before consulting earlier assessments or reviews.
I received no development discussion or author defense.
I compared this revision with the initial SHA-256 `58AE806C1E8AFA5F5A40E8CF0BAD17BD208826DF0C1482F1472E6C1530908227` and found only the added attribution to the generalized Schwartz–Zippel lemma, which I checked separately.
This is an intermediate proof review and makes no Task completion finding.

### The random window

Fix any sequence in (1).
In particular \(\mu a\to\infty\), \(\rho^2a\to\infty\) and \(d^4\log n=o(a)\).
The signed interchanges use at most \(3d(d-1)\) shears, leaving room for the \(g\) final shears.
For a chosen minor, the \(p\) pair representatives and \(d-2p\) singles require just \(d-p\) distinct initial axes.
Each reflected pair then contributes a block of determinant of absolute value two and the singles occupy the complementary axes, including when a single is itself reflected.
This gives a nonzero specialization also for \(p=0,g\).
The specialization need not belong to the sampling grid.
The degree bound \(4d^3\) and the leading coefficient induction bound the probability of any determinant failure by \(4d^3(n^d+2)/M=o(1)\), including both forbidden values on the interior block.
All endpoint columns are primitive by unimodularity, and \(n\sum_{l\ge2}l^{2-d}=o(1)\) handles the interior and its reflection.

After fixing the ends, the nonzero vectors \(p,q\) constrain different independent rows even when their nonzero entries have the same indices.
For fair bit differences, each fixed sign in \(c_j=\pm c_{\bar j}\) gives probability \(3/8\) in one pair.
As \(a=o(n)\), the probability \((3/8)^{N-d}\) for each sign across all pairs is \(o(e^{-a})\).
Markov's inequality thus gives the collision bound, and for signed words the corresponding unrestricted sum of weights is \(e^a\).
On the lower tail the tilt in (7) gains \(\rho^2a/2\) by \(e^{-\rho}\le1-\rho+\rho^2/2\).
Both Markov bounds therefore hold with probability tending to one.

For prescribed net counts, the multinomial factor cancels the factorial of the total length.
All sums of weights converge absolutely at positive intensity.
For each exceptional choice \(p=0\) or \(q=0\), the \(2d\) free ends and \(N-d\) constrained pairs give (8) by the constant coefficient of the squared Laurent series.
At \(\mu^{3/4}\) the positive exponent is \(o(\rho a)\) since \(d=o(\mu a)\) and \(\sqrt\mu=o(\rho)\).
The length penalty is at least \(\rho a\log(1/\mu)/4\), or \(a\log(1/\mu)/8\) for the long words, proving both versions of (9).

### The shifted word

Avoidance of the last label makes the shifted net vector exact, including at the left endpoint.
When \(p,p'\) have rank two, a nonsingular minor fixes two entries of the \(e_1^+\) row and \(q\ne0\) fixes one entry of the \(e_1^-\) row.
The two returns thus cost at most \(H^{-3}\) per word.
In rank one, the numerator and nonzero denominator of \(A\) can be taken from a common coordinate, each of absolute value at most \(2a\).
This includes \(A=0\).
Starting at \(j=N-2\) keeps \(\bar j-1\ge N\), and the descending recursion through \(j=d+1\) recovers exactly \(N-d-2\) counts.
A nonintegral forced value contributes no word.
Each free count sums to \(e^\mu\) in weight, whereas each determined count costs at most \(e^{\mu^2/2}\).
Thus even after summing over \(O(a^2)\) ratios the weight before imposing return is at most \(e^{a/2+o(a)}\).
The original two independent constraints suffice to reduce its mean to \(e^{-a/2+o(a)}\).
With the exceptional contribution above, Markov gives the claimed \(e^{-a/4}\) bound simultaneously with the other finitely many requirements on the window.

### Pressure and coexistence

One realization per sufficiently large dimension now suffices, before choosing test families, rates or a sequence of nearby intensities.
At \(\mu\), (8) contributes at most \(2e^{\mu a}\) since \(a/d\to\infty\), and (7) and (9) give the second bound of (10).
Each endpoint row costs \(O(d^3\log n)\) in logarithmic size, hence even the endpoint entries of the two large rows eventually lie below \(H\).
The coordinate box and the product of row norms both cost at most \(a+o(\mu a)\) in logarithms.
The reciprocal collision probability bounds the binary support from below, giving the collision and support estimates in (2).

The ellipsoid projects injectively because the difference of the two \(U^{\mathsf T}\)-images would be integral with every coordinate of modulus at most \(1/2\).
Its volume bound uses a cube of side \(1/(2\sqrt d)\) in the transformed ball, and the cosine loss is at most \(2\pi^2/16\).
Thus (11) and (10) at \(\mu\) give \(\log\sqrt{\det(VV^{\mathsf T})}\ge a-\mu a-o(\mu a)\).
Conversely (11) and the row bound give the uniform lower estimate on the linear branch.
The empty word supplies zero as a lower bound for \(\log Z\), monotonicity controls the upper bound below \(\mu\), and the cosine sum bounds the upward slope by \(n\).
This proves (3) including the transition point.

At each finite dimension the exponential majorant permits the field derivatives through order four.
The cosine factors bound the factorial moments, and \(h=z/4\) gives the centered exponent \((-hz+2h^2)a=-z^2a/8\).
For every \(t/\mu\to1\), the shifted return estimate loses at most \(e^{2a|\log(t/\mu)|}=e^{o(a)}\) in the middle range.
The omitted upper tail is negligible by (12) with \(z=1/2\), and the probability of any occurrence at the last label is at most \(t\).
This gives the joint probability in (5), with the conditional conclusion at \(t_*\) using the exact mass \(1/2\).

At the two bracketing intensities the wrong side of \(a/2\) has log probability at most \(-3\mu a+o(\mu a)\).
Continuity then gives the equal split even if \(a/2\) is an integer.
At this intensity \(8\mu=o(\rho^2)\) preserves the gap in (10), and \(8\mu<\rho/2\) eventually permits (12) above \((1+\rho)a\).
The fourth moment bound for \(K/a\) makes the first two moments on the discarded events negligible, giving (4).

### Two independent colors

For any tests fixed before sampling and every admissible \(r\), (3) of v1 gives \(\rho=o(r^8)\), \(\log(2+a)=o(r^{24}a)\) and \(|u_*|=O(\mu)=o(r^4)\).
The two disjoint choices of long color have combined probability \(1/2+o(1)\) with \(F\) by independence and (4)–(5).
On \(G\), the shorter length is below \(\lfloor r^2a\rfloor\) eventually, \(k=a+O(\rho a)\) and \(|D|\sim a\) exceeds \(\sqrt{a/r}\).
The combined repetition estimate in v1 counts disjoint equal-label pairs using factorial moments at intensity sum \(2t_*\).
For \(l=\lfloor r^{10}a/2\rfloor\) its exponential base is \(O(\mu/r^{10})=o(1)\).
The field tails at \(z=r^{10}\) dominate the log number of tests, including their complements.
Using the long color on the complement gives the lower count, and adding the short color costs at most \(\rho a\) in the upper count.
Both errors fit the stated \((2\rho+r^{10}+8\mu)a=o(r^2a)\).

The interleaving probability \(K_1!K_2!/k!\) replaces the two factorial denominators by \(k!\).
Given \(J,s\) at equal intensities, specifying a short color and its positions fixes the other signing even with repeated labels.
The logarithmic count is at most \(\log 2+\rho a\log(1/\rho)+2\rho a=o(ra)\).
Division by \(S(J)\) therefore discards probability \(o(1)\) on the forbidden lists.
Consequently \(D^2\sim a^2\) on a restricted event of probability \(1/2+o(1)\), and \(2\operatorname{Var}_{t_*}K\) gives the matching unrestricted moment in (6).

The pressure error in (3) meets the hypothesis in v1.
At unequal intensities the endpoint estimates in v1 apply since the downward perturbation \(r^{10}/4\) stays below \(r^4\) and \(E=o(r^{24})\).
The log likelihood bound per \(a\) is \(\mathcal I(e^{r^4})+o(r^9)\), leaving room for the \(O(r^{10}\log(1/r))\) cost of specifying the short color in v1.
This verifies the use of \(\mathcal H\) with \(D>0\).
There \(K_1\ge(e^{r^4}-3r^{10})a\), so (5) at \(t_1/\mu=e^{r^4}\to1\) adds the required failure of translation.

### Comparison and source scope

For shrinking strict records, irreducibility and positive measure exclude torsion, and the unit constant term excludes zero.
Inverse pairs have no fixed points, so the degrees are even.
Voutier's Corollary 2 applies to the total logarithmic measure \(d h(\alpha)\), giving \(d^4\log n/(\mu a)=O(d^{-5}\log^7 d)\).
These records illustrate the scale only.
In the quotient, multiplication by \(X\) is unimodular and reciprocity makes substitution of \(X^{-1}\) well defined.
The reversal squared multiplies by \(X^{n-1}X^{1-n}=1\).
Every admissible shift preserves divisibility.
For the constructed columns any advancing linear map would multiply the absolute block determinants by one fixed ratio, necessarily one by the two endpoint bases.
The interior block excludes this possibility.
The failure on the long color in (6) therefore distinguishes a property of the polynomial columns without asserting independence of all their minors or producing a polynomial.

The comparison in C933 v101 uses a separate binary law.
Its collision cost tends to \((\log 2)/h\) at fixed block length \(h\) by freeing one bit per block and bounding the coordinate ranges.
Taking sufficiently large windows as \(h\to\infty\) gives the plane zero law, yet shifting its displayed relation by \(h-1\) breaks the final coordinate by a nonzero product.
That comparison supplies no estimate for the present signed word distribution.

I checked the selected decisions and matched the mathematical bodies of C987 v1, C933 v35 and C917 v192 to the digests and applicable independent findings in R2748, R1890 and R1893.
For C933 v101 I checked the current comparison and the forward zero law, including the qualitative Fejér attribution added after R2116.
I used recorded source inspections at their stated scopes without reopening the original literature or auditing external proofs.
For the finite grids, real coordinates satisfy Condition (D) in BCPS18 and dividing Theorem 4.2 on page 319 by the grid size gives the bound \(b/M\).
This supplies the attribution for the complete local proof.
I found no unresolved mathematical premise at the reviewed scope.
I did not review the other conclusions of those earlier claims, development history or any strategy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite windows](../../claims/Yin_C_G0987_v2.md#statement) | Every prescribed sequence in (1), simultaneous column properties, (2)–(6), both intensity choices and all admissible tests and rates. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0987_v2.md#construction) | Fixed shear product, paired and single specializations, finite grids, simultaneous determinants, primitivity and reversal. |
| [Finding](#finding) | [Net counts](../../claims/Yin_C_G0987_v2.md#weights) | Fair bit collisions, ordered word weights, independent rows, both exceptional vectors and (7)–(9). |
| [Finding](#finding) | [One shift](../../claims/Yin_C_G0987_v2.md#shift) | Avoidance, both ranks, recursion endpoints, zero ratio, weight and probability bounds. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0987_v2.md#pressure) | Common realization, (10)–(11), size, torus projection, both volume bounds and uniform error. |
| [Finding](#finding) | [Two peaks](../../claims/Yin_C_G0987_v2.md#peaks) | Field derivatives, (12), all nearby intensities in (5), exact split, concentration and variance. |
| [Finding](#finding) | [Two colors](../../claims/Yin_C_G0987_v2.md#pairs) | Both classes, joint sign law, all count restrictions, restricted and full moments and unequal intensities. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0987_v2.md#comparison) | Quotient automorphism, reversal, consecutive blocks, impossibility of a linear shift and limits of the example. |
| [Finding](#finding) | [C987 v1](../../claims/Yin_C_G0987_v1.md#statement) | Ordered returns, pressure error, test quantifiers, (3), both classes and the probability conclusion at unequal intensities. |
| [Finding](#finding) | [Record columns](../../claims/Yin_C_G0987_v1.md#records) | Degree, total measure, powers modulo a strict record and the ellipsoid estimate. |
| [Finding](#finding) | [Interleaving](../../claims/Yin_C_G0987_v1.md#weights) | Occurrence bijection, (7) and conditional uniformity at equal intensities. |
| [Finding](#finding) | [Label tails](../../claims/Yin_C_G0987_v1.md#counts) | Single fields, combined factorial moments, (9)–(10) and the union over prescribed sets. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G0987_v1.md#ends) | Length estimates at the two tilted intensities. |
| [Finding](#finding) | [Position count](../../claims/Yin_C_G0987_v1.md#equal) | Short color count in (12) and its use at a smaller cutoff. |
| [Finding](#finding) | [Unequal law](../../claims/Yin_C_G0987_v1.md#unequal) | Likelihood, count and signing restrictions and high probability with positive difference. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, units, reciprocity and parity only. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0917_v192.md#statement) | Polynomial hypotheses, quotient and powers. |
| [Finding](#finding) | [Monic division](../../claims/Yin_C_G0917_v192.md#arithmetic) | Integral basis, unimodular multiplication and divisibility. |
| [Finding](#finding) | [Binary zero law](../../claims/Yin_C_G0933_v101.md#statement) | Comparison with plane convergence to the uniform circle law. |
| [Finding](#finding) | [Binary sign law](../../claims/Yin_C_G0933_v101.md#signs) | Common first coordinate, reciprocal probability polynomial and collision mass. |
| [Finding](#finding) | [Forward implication](../../claims/Yin_C_G0933_v101.md#limit) | Vanishing collision cost gives the plane law for arbitrary columns with first coordinate one. |
| [Finding](#finding) | [Earlier example](../../claims/Yin_C_G0933_v101.md#columns) | Fixed block limit, diagonal sequence and failure under translation by one less than the block length. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author manuscript v1, Section 1, pages 1 and 4. |
| [Finding](#finding) | [Voutier bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative bound on printed page 169 giving reciprocity. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded source coverage and scope of the endpoint qualification. |
| [Finding](#finding) | [Circle mean](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered corollary (1.2) with integrable boundary zeros in the earlier comparison. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative uniform approximation in the earlier comparison only. |
| [Finding](#finding) | [Grid source](../literature/BCPS18/readme.md#edition) | Journal edition, printed pages 310–333. |
| [Finding](#finding) | [Finite grids](../literature/BCPS18/readme.md#grid) | Condition (D) on page 311 and Theorem 4.2 on page 319 for the real grids in the local argument. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 law, counts, endpoint estimates, unequal probability and record specialization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict record reduction. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | Independent coverage of the quotient description and integral power basis. |
| [Finding](#finding) | [R2116](Yin_R_G2116_v1.md#finding) | Earlier comparison, forward zero law and its source qualification. |
