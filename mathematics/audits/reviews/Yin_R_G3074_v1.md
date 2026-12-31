---
author: Yin
---

# Independent review of the annulus estimate and prime level products

## Finding

At 2026-12-31T07:52 UTC I completed an isolated independent review for Sheng Yin of the entire mathematical body of [C1013 v2](../../claims/Yin_C_G1013_v2.md#statement).
The SHA-256 of the full working file was `7E01375A256A16B998AF30F5031850723E1367860098A2B3216F36FB5D9EA640`.
I was the reviewing agent in a fresh context and took no part in developing the proof.
The assignment supplied the fixed revision, the points to test and background on earlier adoptions.
I formed my findings from this revision, the mathematical passages of its three cited source units and the indicated comparisons in C1012 v4 with decision histories withheld.
I then checked the source inspection records and the scope of the C1012 v4 selection.
I used no other version of the candidate, prior project review or author defense.

I find (4) and (17) proved under their stated hypotheses, along with both consequences under the conditions in the final section.
The uniform gap sentence at the end of the statement needs the integer qualification given in that section or a uniform positive lower bound for the coefficient quotient.
I find a gap in that inference if the sentence covers every admissible real list.
This review establishes no Task conclusion.

### The phase count and the radial integral

For a transformed polynomial of degree $h$ in the second variable, write $q_0,q_h$ for the extreme coefficients after removal of monomials.
They are nonzero integer polynomials since the change of exponents is bijective.
Off their finitely many exceptional phases, adding the two root formulas gives the sum of absolute logarithms with multiplicities.
Its integral with circle probability is $2m(P)-m(q_0)-m(q_h)$ because reversal preserves the fiber mean and the torus substitution preserves Haar probability.
Both subtracted terms are nonnegative, giving $4\pi m(P)$ with unnormalized phase.
This includes $h=0$ with an empty root sum, repeated roots and unit circle roots.

The rows $(-b,m),(r,s)$ have determinant $-1$, with inverse giving $f=Z^{-s}W^m$ and $g=Z^rW^b$.
At a crossing $\log|W|=F_a/m$ and $(L_0)_y=mF_a(R_a)_y$.
Writing $\psi=\arg Z$ locally, the coordinate $-y/p+i\theta$ gives $\psi_\theta=-p(L_0)_y$ and $\psi_y=(L_0)_\theta/p$.
At a regular crossing $(L_0)_y\ne0$, so substitution of $y'=-(L_0)_\theta/(L_0)_y$ gives absolute phase derivative $p|(L_0)_y|+(L_0)_\theta^2/(p|(L_0)_y|)$ even when $(L_0)_\theta=0$.
Its product with $\bigl|\log|W|\bigr|$ is at least $pF_a^2|(R_a)_y|$, independently of the rational denominator and the sign of $F_a$.
A constant first coordinate cannot give a regular crossing.

Strict radial monotonicity gives the local graphs, and the nonzero phase derivative permits injective phase intervals shorter than a turn.
After subtracting earlier graphs in the countable cover, each Borel piece projects injectively to angle and to phase, with the angular seam counted once.
The substitution on each piece counts each source point once even under repeated winding.
A fixed pair $(Z,W)$ determines a unique original pair, so the single bound $e$ covers all pieces and copies together.
Distinct roots at one phase are summed separately and root multiplicity can only enlarge the upper bound.
The exceptional pairs and coefficient zeros exclude finitely many phases for each chart, with null preimages on every regular piece.
No common exceptional set over slopes is needed.

Each finite family of regular crossings persists in disjoint radial neighborhoods with continuously varying weights as the angle and slope vary.
Consequently the full sum is lower semicontinuous, and exhaustion of its open strict subgraph by compact subsets gives the same direction of semicontinuity for the integral.
A violation of (7) would persist at a rational slope.
Radial substitution on each component of $(R_a)_y\ne0$ contributes a second factor $|(R_a)_y|$.
The complement contributes zero and integrating over a slope interval of length $2M$ gives (8).
On compact interior radial segments the clipping thresholds have finitely many hits unless the ratio is constant, which also gives the asserted derivative rule almost everywhere.

### Uniform bounds and recovery of the arrays

For $|t|\le\rho<1$ the absolute series in (1) is bounded by $\|x\|_\infty\rho/(1-\rho)^2$.
Each entry uses two progressions with geometric denominator $1-e^{-\ell y}$.
For $v$ both initial exponents are at least $\delta p$, which gives the uniform exponential bound and permits a common $Y_0$.
For fixed $\ell$, distinct frequencies and permutation over all labels give squared norm at most $\|x\|_2^2/[p\ell^2(e^{2\ell y/p}-1)]$ before taking real parts.
Taking square roots before summing in $\ell$ handles frequency coincidences between different terms and gives the $K^{-1/2}$ tail in (9).

In the restricted norm, (8) costs $4Me\,m(P)/p^2$ after division by $2\pi p$.
Weighted Cauchy–Schwarz multiplies this bound by at most $4|1/y-1/z|/\delta^2$ for the squared clipped difference.
For fixed $K$, the approximating quotient lies in the clipping interval with $M=C_1H\log(2K)$, so the discarded norm is $O_{\delta,C}(\|w\|_2/\sqrt K)$.
Dividing by $\|w\|_2$, taking the limit superior along the sequence and then increasing $K$ proves (11) even for unbounded $H/\|w\|_2$ or repeated primes.

In (13) the coefficient at total divisor $r$ after substitution is $r^{-1}\sum_{\ell\mid r}\mu(\ell)$, which vanishes for $r>1$.
For $v$ the support restriction kills every coefficient of index below $\delta p$.
Thus on $j\le n$ each inverse term is a restriction followed by insertion at multiples of $\ell$, and only $\ell\le1/\delta$ can contribute.
Writing $S=\sum_{\ell\le1/\delta}1/\ell$, the coefficient norm there is at least $\delta/S$ for every retained label.
Cosine orthogonality and the upper bound on $|F_a|$ give (14) with $c=\delta e^{-y/2}/(2\sqrt{2}CyS)$.

At the fixed larger radius parameter $z$, exponential decay makes the second ratio involving $v$ at most $c/2$ in absolute value.
The difference of those ratios therefore has angular norm at least $c/2$ separately for each label.
Since $\lambda_a$ is independent of angle, (12), (9) and (11) give $\|\lambda\|=O_{\delta,C}(\|w\|_2)$ in the restricted norm.
The resulting bound for $\|R(z)-\lambda\|/\|w\|_2$ is $O_{\delta,C}(z^{-3/2}+e^{-\delta z}/z)$.
Taking the limit superior along the sequence in (11) at fixed $y,z$ and then sending $z$ to infinity gives $\|R(y)-\lambda\|=o(\|w\|_2)$.
At fixed $y$ the upper bound on $|F_a|$ and the weight floor $e^{-y/2}$ now yield (15).

For the second inversion the part through fixed $K>1/\delta$ costs at most the harmonic sum through $K$ times the norm in (15).
Beyond $K$ the term with $\lambda_a$ vanishes exactly.
For $h\le n$ all divisors $h/r$ are prime to $p$, so the full label norm of $D_{a,h}(w)$ is at most $\|w\|_2\sigma_{-1}(h)$.
Counting simultaneous multiples bounds the mean square of $\sigma_{-1}$ by $(\sum_{r\ge1}r^{-3/2})^2$ since $\operatorname{lcm}(r,s)\ge\sqrt{rs}$.
Thus the squared cost of one omitted term is at most a constant times $\|w\|_2^2 n/(p\ell^3)$, with zero cost for $\ell>n$.
Summing the norms gives $O(\|w\|_2/\sqrt K)$ uniformly.
This estimate uses averaging over labels for the common array $w$.
As $j/a$ runs through $G$, the recovered squared norm is at least $\delta^2\|w\|_2^2|\mathcal A|/p\ge\delta^3\|w\|_2^2$, contradicting (10).

### Products and scope of the gap

Since $1\le u\le n$, both $u$ and $2u$ lie strictly between $0$ and $p$.
Each theta product enumerates both signed progressions for its argument once, and its logarithm series converges locally absolutely.
The fourth power in the denominator contributes $4x_s$ and the doubled numerator contributes $-x_{s/2}$ at label $s$.
The powers of $t$ give the stated slopes by $\log|t|=-y/p$.
This uses the assumed single-valued functions in (16) and tolerates arbitrary constant phases.

The involution given by $k$ has no fixed label, and $c_1=0$ separates the supports before applying $J$.
Subtracting a permutation from four times the identity gives bounds $3$ and $5$ in both norms, hence separation at least $3/5$ even if the transformed supports overlap.
In particular $\|v\|_1\le10$, $\|v\|_2\ge3\sqrt2$, $|A_a|\le1/2$ and $|b_a|\le\|x\|_1/2$.
Each support label excludes at most $\delta p+1$ choices.
Choosing signed representatives for $ka$ and $a$ shows that a small difference of their absolute representatives forces a small representative of $(k-1)a$ or $(k+1)a$.
These multipliers are nonzero, leaving at least $(p-1)/2-6\delta p-6\ge\delta p$ labels for $\delta=1/100$ and large $p$.
Restricting to these disks with $C=C_0+11$ preserves the equation and the repetition bound.
With $H=5\|x\|_1$ the quotient $\|w\|_2^2/H$ in (4) is at least $(9/5)\sum c_s^2/\sum |c_s|$, giving (17).

When $e\le p^2$ the resulting bound is uniform for nonzero integer lists since $c_s^2\ge |c_s|$ termwise.
The growth assumptions in the last section give $\sum |c_s|=O(p^2)$ and hence the asserted linear lower bound.
The unqualified sentence in the statement follows a reference to every nonzero list, while (16) explicitly allows real entries in the log moduli.
For those entries the quotient scales by $|\epsilon|$ under multiplication of the list by $\epsilon\ne0$.
The proof gives no uniform lower bound for that quotient in the general real case.

In particular, single-valuedness of the combined product alone permits fractional entries.
For $p=29$, $k=12$ and $T=(1,2,3,4,6,8,11)$ in the indicated order, take $c_2=c_4=c_6=c_8=1/2$ and the remaining entries zero.
Directly summing the differences $[d(ksa)-d(sa)]/2$ over these four indices gives orders $(9,-3,-2,0,-12,2,0)$ for $a$ in this order and their negatives for $ka$.
Thus the combined leading powers are integral and the remaining factors admit holomorphic logarithms, although the quotient is $1/2$.
This check concerns only single-valuedness of the product.
Arbitrary rescaling can violate the hypotheses, and I have no counterexample to a uniform gap under all of them.
I leave that broader assertion unresolved.

### Source completeness and reliance

I found adequate local source evidence for the analytic inputs used here.
Section 1 on pp. 1–2 of Den09, arXiv:0905.0604v1, supplies Haar normalization and logarithmic integrability for nonzero Laurent polynomials.
The root sum is the deduction in the Den09 unit from Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2).
The specialized polynomials and reversals are analytic across the closed disk with nonzero center off the excluded phases, and boundary zeros have integrable logarithms and zero correction.
Theorem 1.7.15 on pp. 200–201 of the Tao11 preliminary edition applies to the nonnegative Borel crossing sums on products of finite measure spaces and separately to both parts of the integrable logarithms.
The duplicated integral in Theorem 1.7.21 plays no role.
I accepted these statements at the cited inspection scope without a fresh audit of the originals.
C1012 v4 provides comparisons for the phase and projection calculations.
The argument here derives the needed local inequality directly and imports no rational parametrization, reflection factor, field degree or global flux identity.

<a id="integer-lists"></a>
## Verification of the revised exponent hypotheses

At 2026-12-31T07:54 UTC I independently rechecked the [revised statement](../../claims/Yin_C_G1013_v2.md#statement) as the original isolated reviewer for Sheng Yin.
I took no part in the revision.
The SHA-256 of the entire revised working file was `609D6861B932FF967CF25A7C96F86A559F8D3605811D3EA9CE8FCA3C58D8106D`.
Reversing exactly the three supplied sentences in memory restored the full file digest `7E01375A256A16B998AF30F5031850723E1367860098A2B3216F36FB5D9EA640` of the [original finding](#finding).
I verified that the four original input files were unchanged and retained the earlier checks of the unchanged arguments and source interfaces at their [recorded scopes](#review-bindings).

I compared the new quantifiers with the [product hypotheses and estimate](../../claims/Yin_C_G1013_v2.md#products) and the [final consequences](../../claims/Yin_C_G1013_v2.md#limits).
For every admissible nonzero real list with $c_1=0$, (17) retains the factor $\sum c_s^2/\sum |c_s|$ even when the list depends on $p$.
The constants and the threshold for $p$ are independent of that choice for fixed $C_0$.
For integer lists this factor is at least one, so $e\le p^2$ gives $m(P)\gg_{C_0}1$.
This qualification resolves my objection.
Together with the original independent checks, this reread covers the entire revised C1013 v2 at the stated digest, with no remaining proof gap or unresolved source dependency in its stated scope.

<a id="display-layout"></a>
## Administrative check of equation (5)

At 2026-12-31T08:00 UTC I verified that the SHA-256 of C1013 v2 up to but excluding the LF immediately before `## Assessment history` was `EB5F659A7D1C72CF82D307E19B48B7212827F9D1E0B9E98C869897B062E7CA88`.
Restoring only the line break and indentation before the sum in (5) in memory recovered the reviewed digest `609D6861B932FF967CF25A7C96F86A559F8D3605811D3EA9CE8FCA3C58D8106D`.
The explicit TeX space after the integral is preserved, so the formula, its meaning and the scope of the existing review are unchanged.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v2 statement](../../claims/Yin_C_G1013_v2.md#statement) | I checked (1)–(4), all uniformity and repetition quantifiers and the qualification needed for the product corollary. |
| [Finding](#finding) | [Context of C1013 v2](../../claims/Yin_C_G1013_v2.md#origin) | I distinguished the assumed common integral relation from the motivating projection comparison. |
| [Finding](#finding) | [Monomial chart](../../claims/Yin_C_G1013_v2.md#chart) | I checked the coefficient terms, inverse chart, phase speed, exceptional phases and counting across all copies in (5)–(7). |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_G1013_v2.md#clip) | I checked persistence, measurability, extension to real levels and the weighted radial integral in (8). |
| [Finding](#finding) | [Series bounds](../../claims/Yin_C_G1013_v2.md#series) | I checked convergence, the label and frequency sums in (9) and the uniform strip. |
| [Finding](#finding) | [Ratio comparison](../../claims/Yin_C_G1013_v2.md#slope) | I checked normalization, removal of clipping and the quantifiers in (10)–(12). |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G1013_v2.md#invert) | I checked both uses of (13), the slope norm, (14)–(15), the averaged inverse tail and the contradiction. |
| [Finding](#finding) | [Prime level products](../../claims/Yin_C_G1013_v2.md#products) | I checked (16)–(17), the signs, norm separation, label count and restriction of the disks. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1013_v2.md#limits) | I checked the integer and growth hypotheses and the limits of the real exponent inference. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, natural logarithms and integrability for the nonzero Laurent inputs. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, removal of zeros at the origin and reversal. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered hypotheses, multiplicities and the boundary convention in (1.2). |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | I checked both orders using Theorem 1.7.15 for the logarithmic parts and regular crossing sums. |
| [Finding](#finding) | [C1012 v4 setting](../../claims/Yin_C_G1012_v4.md#statement) | I compared the definitions of the projections and the meaning of the covering degree at the cited interface. |
| [Finding](#finding) | [C1012 v4 phases](../../claims/Yin_C_G1012_v4.md#arcs) | I compared the local logarithm and phase derivative with the derivation in cylindrical coordinates. |
| [Finding](#finding) | [C1012 v4 projection comparison](../../claims/Yin_C_G1012_v4.md#angle) | I identified the motivation for varying the integral row and checked that the flux formula supplies no premise. |
