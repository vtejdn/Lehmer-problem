---
author: Yin
---

# Independent review of interpolation on a Frobenius graph

## Finding

I found no mathematical gap in (1)–(7) or in the stated limits of [C1036 v3](../../claims/Yin_C_G1036_v3.md#statement).
For fixed $0<\epsilon<1$ and any allowed parameter sequence with $D\mu/d=o(W)$, the subset in (5) works simultaneously for every nonzero polynomial in the coefficient box on each sufficiently late record.
Under the additional width bound in (6), the probability estimate covers the existence of even one polynomial of height at most $(1-\epsilon)W$ satisfying the retained primes.

At 2027-01-01T17:48 UTC I reviewed the entire working file for Sheng Yin as an isolated agent with no role in developing the proof.
The SHA-256 of the reviewed bytes was `9791D452BF34E38AFC40A2BA549EA86BC5432D305DE3AAFC088A453D7879A416`.
I first read the candidate and the relevant mathematical arguments of the cited Claims with assessment histories withheld.
For C241 v1 I isolated the later lifting section separately.
I formed my initial findings before consulting the selected input decisions, earlier review findings and source audits.
I received no proof-development dialogue or defenses.
This finding covers the intermediate Claim only.
I use the notation of (1)–(3), with common integer precision $s\ge1$, positive integer powers $a,c$ and $1\le k\le m$ on each record.

### Records and the orbit size

The measure includes the logarithm of the absolute leading coefficient and counts every root with multiplicity.
At multiplicative measure at most two, the coefficient of $X^{j-i}$ in a polynomial of degree $j$ has modulus at most $2\binom ji$.
This gives attainment through each bounded degree, including the constant competitor two.
Thus failure of a gap forces infinitely many strict decreases, and every shrinking sequence of records has $d\to\infty$.
Below $\log 2$ a minimizer at a strict decrease has leading coefficient of modulus one, has no removable zero root and has constant coefficient of modulus one.
A proper factorization would yield a lower-degree positive competitor by additivity.
After the sign choice the roots are nontorsion units, and Smy71 applies once $e^\mu$ is strictly below the cubic threshold.
Inversion then has no fixed point.

For any $n\ge1$ put $K=\mathbb Q(x)$, $L=\mathbb Q(x^n)$ and $\gamma=N_{K/L}x$.
Over each embedding of $L$ the images of $x$ have equal modulus, so the positive parts of their logarithms sum to the positive part of the logarithm of the corresponding norm modulus.
Counting repetitions gives $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$.
If $L$ were proper, the unit $\gamma$ would contradict the strict decrease even when its measure equals $\mu$.
This works for all positive powers on the same record.
Distinct roots therefore have nontorsion quotient, and a torsion product forces the two roots to be inverses.

The compressed degree is $d$ and there are $d/2$ labels.
I checked the application of C345 v270 (1) with measure ceiling one.
For the size estimate in v264, distinct labels give multiplicatively independent roots since a power relation and equality of their positive heights force equal absolute exponents.
Their joint degree in one block is at most $2db$ and at most $d^2$.
AD99, Theorem 1.6, uses the product $(\mu/d)^2$ with exponent $2(3(3!)^2-2)=212$, giving $b\gg d/\log^{212}(3d)$ here.
The primitive alternatives in v268 and the exclusion in v269 concern the same labels and fixed ceiling.
I used the separate review of v269 for the exclusion left to it by the v270 review.
In v270 the kernel on blocks has projection of index at most $u!$ on each of the $u$ blocks, so its derived group surjects on each $A_b$ for large $d$.
A diagonal link would identify point stabilizers across blocks and give a block of size between two and $u$, below the uniform bound.
This checks why the action on a single block can fix all other labels.

The fiber of the pair orbit above $i$ is invariant under the stabilizer of $x_i$.
Deleting the label of $i$ from the block of $j$ if present leaves at least $b-1$ labels.
Squaring a lift of a three-cycle there fixes $x_i$ and induces the inverse three-cycle.
These cycles are transitive for large $d$, giving $m\ge b-1$ without controlling orientations.
Transitivity on roots gives multiplicity $m$ in each projection of the orbit.

### Good primes and weights

At the chosen place the decomposition group surjects on the residue Galois group.
The residue extension is finite and separable, and distinct reductions identify the permutation that any lift of residue Frobenius induces on the roots.
Thus $\pi_p\in G$ and applying it to each matched pair shows that $I_p$ is a union of cycles.

I checked the lifting argument in the free complete algebra $B$ of the candidate.
The distinct residue factors give the product by divisibility and equality of dimensions.
An inverse modulo $p$ lifts by a geometric series, so a Newton correction at a simple residue root doubles the precision.
The divided difference for two lifts is a unit, giving uniqueness.
Applied to $U^2-U$ this makes the lifted idempotents orthogonal with sum one.
In each complete summand, successive expansions in lifts of a residue basis give spanning, and cancellation of a common power of $p$ followed by reduction gives independence.
Hence the rank is $f_g$.
Separation and the unit criterion write every nonzero element as $p^t$ times a unit.

Squarefreeness gives an invertible derivative at $\bar\xi^p$.
Substitution of the lifted root $\beta$ is invertible by its determinant modulo $p$ and fixes the lifted idempotents.
Evaluation at $x_i$ selects exactly the summand of its residue factor and sends its units to units because their inverses also evaluate integrally.
Evaluation therefore detects membership in $p^s B_g$ at every root in the cycle, including the zero element with infinite valuation.
Uniqueness of the root with the prescribed reduction gives $\beta(x_i)=x_{\pi_p(i)}$.
The relation $\beta-\xi^p\in pB$ gives (8) at precision one.
The full precision in the index calculation uses $\beta$ itself.

For $n=\lfloor u/2\rfloor$ each prime power contributes at most one copy of $\log p$ to the central binomial logarithm.
Subtracting the $O(\sqrt u\log^2 u)$ contribution of higher powers leaves $\vartheta(u)\ge u\log2-o(u)$.
The dyadic upper bound costs $O(d)$ below the window.
The squared Vandermonde row bound costs at most $d\log d+2(d-1)\mu$ for excluded discriminant primes.
This leaves the constant $8\log2-1>4$ before the loss from forbidden pairs.

By (8) and the unit condition, each forbidden match contributes at least one to the valuation of a factor of the norm at exponent $p-1$ or $p+1$.
Both norms are nonzero by nontorsion, and their logarithms sum to at most $2d\log2+2p\mu$.
Thus $e_p/d\le 2\log2/\log d+16\mu=o(1)$ uniformly.
Since $\sum_{\mathcal O}m_{\mathcal O}=d-2$, the weighted mean of $W_{\mathcal O}$ with weights $m_{\mathcal O}/(d-2)$ is $s\sum_p(d-e_p)\log p/[d(d-2)]$.
Any maximizer gives $W\ge4s\log d$, and $w_p\le s\log p/m\le W/m$ even for varying common $s$.

### The pair norm and the determinant

Each powered root generates its original field by inclusion and equality of degrees.
The pair field therefore has exactly the $dm$ embeddings indexed by the orbit.
Vanishing anywhere propagates to all $m$ distinct powered second coordinates over that first root.
The degree in $Y$ is at most $m-1$, so all the coefficients vanish there, impossible by their degrees in $X$.
This also covers $k=1$ and $k=m$.

Each selected factor contributes its truncated valuation to the lower estimate for the same positive integer $R(F)$, independently of the choice of place at other primes.
Integrality of the remaining factors and unique factorization of that integer justify summing (9) over primes.
At infinity each coordinate occurs $m$ times, giving $\log R(F)\le dm\,h(F)+mD\mu$.
This gives (4), and for $h(F)\le H=(1-\epsilon)W$ the total deficit is at least $3\epsilon W/4$ once $D\mu/d\le\epsilon W/4$.
This last condition follows along each permitted parameter sequence for fixed $0<\epsilon<1$.

The height cutoff gives finite families of integer polynomials, and adjoining a prime can only shrink the family and its $K$-span.
For a nonempty witness chain, $1\le r=\dim_K V_0\le k$ because evaluation of the coefficient polynomials at $x^a$ is injective.
Backward extension retains the actual polynomials even at equal dimensions and starts with the empty basis if $V_L=0$.
When the dimension stays constant, the retained rows at $t$ already satisfy the new prime.
The witness has a unique expansion in the initial basis supported on those rows.
Restriction to one nonsingular initial minor determines these same coefficients.
The adjugate clears them in $\mathbb Z[x]$ with one multiplier $\Delta$ and the equality then holds on every column, proving (13).

Applying each first-coordinate embedding and substituting the specified second coordinate makes the right side integral of valuation at least $s$ at every matched index.
Integrality of the determinant supplies the zero lower bound wherever needed.
Thus $v_p(\sigma_i\Delta)\ge (s-v_p F_t(x_i^a,x_{\pi_p(i)}^c))_+$ for $p=p_t$ and $i\in I_p$.
Summing yields $dm\,\delta_p(F_t)\le(\log p)v_p(|N_{K/\mathbb Q}\Delta|)$ as in (14).
Each embedding occurs once here.
All equal-dimension steps use distinct rational primes and the same nonzero integer $|N_{K/\mathbb Q}\Delta|$.
A restricted row has Euclidean norm at most $e^H\max(1,|x_i|)^{a(d-1)}$ by the coefficient sum.
Consequently the sum of the corresponding deficits is at most
$$
\frac{\log|N_{K/\mathbb Q}\Delta|}{dm}
\le\frac r m\left(H+\frac{a(d-1)\mu}{d}\right)
\le\frac{k}{m}W.
$$
The last inequality uses $r\le k$ and $a(d-1)\mu/d\le D\mu/d\le\epsilon W/4$.
The witness threshold bounds the weight of these steps by $4kW/(\epsilon m)$.
Each strict inclusion of $K$-spaces lowers dimension by at least one.
There are at most $r$ such steps, including a possible last drop to zero, and each costs at most $W/m$.
Adding both contributions proves (16).
The empty chain has zero cost.

### Selection and random retention

A surviving polynomial has zero deficit on the prescribed primes.
The total deficit bound forces an unused positive weight with deficit at least $\epsilon w_p/4$.
Adding such primes must end with no survivors since there are finitely many primes.
The bound on every witness chain gives (5) with the strict height conclusion because the excluded height range includes equality.

Let $U$ be the total weight revealed and $A$ the weight revealed with bit one.
Revealed primes account for at most $U$ of the deficit.
While $U<\epsilon W/4$ and a survivor exists, the unrevealed deficit exceeds $\epsilon W/2$, so an eligible prime can be selected before seeing its bit.
Deterministic choices from the revealed history preserve conditional fairness.
The retained steps alone form a witness chain since a zero bit leaves the family unchanged.
For $t=m w_p/W\in[0,1]$ the conditional expected multiplier of $Z=\exp((m/W)(U/4-A))$ is $(e^{t/4}+e^{-3t/4})/2$.
Convexity bounds it by one since the endpoint values are one and less than $(4/3+4/7)/2<1$.
Freezing at the bounded stopping time therefore gives final expectation at most one.

A short polynomial satisfying the entire retained set satisfies every intermediate set $S$ of primes already revealed with bit one.
Such a survivor forces $U\ge\epsilon W/4$ at stopping.
The width restriction gives $A\le(1+4/\epsilon)kW/m\le\epsilon W/32$.
Hence $U/4-A\ge\epsilon W/32$ and the probability is at most $e^{-\epsilon m/32}$.
The orbit and parameters are fixed before sampling, so this estimate makes no simultaneous assertion over different parameter choices.

### Index and limits

For $a=c=1$ each chosen cycle contributes the entire additive quotient $B_g/p^sB_g$ of size $p^{s f_g}$.
Completing by zero and using the power basis shows surjectivity using $A_0$ alone.
Coefficientwise Chinese remaindering gives simultaneous surjectivity, also when some products are empty.
The kernel therefore has index $J=\prod_{p\in T}p^{s|I_p|}$.
Taking each of the $N=dk$ coordinates from zero through $\lfloor J^{1/N}\rfloor$ gives more than $J$ vectors even for $J=1$.
A collision yields a nonzero polynomial of length at most $NJ^{1/N}$ and $\log J/N=(m/k)W(T)$, proving (7).

For $k=o(m)$ the subset in (5) has weight $o(W)$.
At $k=m$ the lower error from (4) is $(d+m-2)\mu/d$ and the upper error is at most $\log(dm)\le W/2$.
Thus for $a=c=1$ and $k=m$, every sequence of subsets with $W(T)=o(W)$ admits nonzero polynomials satisfying $T$ with height at most $(1/2+o(1))W$.
This rules out the conclusion of (5) with $W(S)=o(W)$ in that regime for fixed $0<\epsilon<1/2$.
Transposition sends the matched index set to $\pi_p(I_p)$ on the inverse graph and exchanges the two degree restrictions.
The argument supplies no simultaneous cheap representatives or bound for the signed integral mentioned in S100.
Neither alternative in the unrestricted problem follows from this argument.

### Source coverage

I found the source identifications and applicability sufficient at the uses below.
Den09 supplies the Haar probability convention.
The one-variable sum follows by removing the monomial at zero and using Hay59 (1.2) at radius one, where interior terms cancel the negative logarithms and boundary zeros have integrable logarithms.
The separate height wording in Den09 and the defective electronic display of Hay59's general theorem are unnecessary here.
Smy71 supplies the strict reciprocity threshold and The26b supplies residue surjectivity.
The determinant estimate cited from Smy08 is proved locally.
I relied on the recorded source inspections and the fixed Claim reviews at their stated scopes.
I did not reread the external originals or independently reprove the full group classification inputs.
R519 records a self-review of C241, and I checked the lifting and evaluation argument directly here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1036_v3.md#origin) | I checked the distinction between the single-orbit calculation and its motivating comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v3.md#statement) | I checked all hypotheses, the normalization, the order of choices and (1)–(7). |
| [Finding](#finding) | [Orbit size](../../claims/Yin_C_G1036_v3.md#pairs) | I checked power preservation, inverse labels, the stabilizer and both projection counts. |
| [Finding](#finding) | [Local algebra](../../claims/Yin_C_G1036_v3.md#local) | I checked the residue permutation, the lifted components and the exact valuation test at every precision. |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G1036_v3.md#primes) | I checked both prime estimates, the discriminant loss, forbidden matches and the weighted maximum. |
| [Finding](#finding) | [Pair norm](../../claims/Yin_C_G1036_v3.md#norm) | I checked nonvanishing throughout the powered orbit and the normalization of (9)–(10). |
| [Finding](#finding) | [Common minor](../../claims/Yin_C_G1036_v3.md#minor) | I checked (11)–(16) for every witness chain, including rank losses and a zero final space. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G1036_v3.md#selection) | I checked the positive witness threshold and finite exhaustion of short polynomials. |
| [Finding](#finding) | [Independent retention](../../claims/Yin_C_G1036_v3.md#probability) | I checked the conditional law, stopping, the retained chain and the exponent in (6). |
| [Finding](#finding) | [Coefficient index](../../claims/Yin_C_G1036_v3.md#index) | I checked the integral kernels, simultaneous surjectivity, the cube bound and full width. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v3.md#limits) | I checked both width regimes, the restriction on epsilon and the transposed graph. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minima in (9), unit and reciprocity arguments and descent for every power. |
| [Finding](#finding) | [C345 v270 (1)](../../claims/Yin_C_G0345_v270.md#statement) | I checked the natural alternating factors and uniform block size at ceiling one. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked where independent block actions follow from the kernel projections and exclusion of linked blocks. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked singleton compression and identification of the two-element labels. |
| [Finding](#finding) | [C345 v264 block](../../claims/Yin_C_G0345_v264.md#block) | I checked the two-coordinate joint degree and the exponent in the size estimate. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | I checked that the primitive alternatives apply uniformly to the same minimal blocks. |
| [Finding](#finding) | [C345 v268 subdirect argument](../../claims/Yin_C_G0345_v268.md#normal) | I checked the induction on simple factors used in v270. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | I matched all three excluded action types with the alternative in v268. |
| [Finding](#finding) | [C926 v29](../../claims/Yin_C_G0926_v29.md#blocks) | I checked the three-cycle argument for an invariant fiber without using its separate fixed-prime estimates. |
| [Finding](#finding) | [C241 v1](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | I checked the unramified idempotent and simple-root lifts under squarefree reduction. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | I checked the binomial and dyadic estimates and the explicit lower constant retained in C1036. |
| [Finding](#finding) | [C1030 v4 coefficient count](../../claims/Yin_C_G1030_v4.md#index) | I compared the coset argument only. |
| [Finding](#finding) | [C1030 v4 norm](../../claims/Yin_C_G1030_v4.md#norm) | I compared the use of one integer across many positions only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated contract scope of the cited continuation. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and unrestricted class for the record reduction. |
| [Finding](#finding) | [S100 comparison](../../strategies/Yin_S_G0100.md#mechanism) | I checked which simultaneous representative and signed integral questions remain outside the conclusion. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula in the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the published theorem on p. 169 to the monic irreducible minimizer below the strict threshold. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC and 09ED in the 15 October 2026 snapshots for the splitting field over the rational numbers. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked arXiv v2, §9, (33) for the polynomial discriminant with nonzero absolute value. |
| [Finding](#finding) | [AD99 U001](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the published Theorem 1.6 at dimension two in the block estimate of C345 v264. |
| [Finding](#finding) | [AD99 product bound](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked the absolute joint degree and the exponent on the logarithm. |
| [Finding](#finding) | [R519 v1](Yin_R_G0519_v1.md#current-prime-repetition-finding) | I verified the cited self-review covers C241 v1 and its local Frobenius construction. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of C933 v35 (9) and the relative norm identity. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I checked the independent evidence for compression and the two-height substitution. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | I checked coverage of the primitive alternatives and subdirect argument. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | I checked the separate independent coverage of the classical exclusion at fixed measure ceiling. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked independent coverage of (1) and the boundary of its reliance on v269. |
| [Finding](#finding) | [R1826 v1](Yin_R_G1826_v1.md#finding) | I checked the independent coverage of the stabilizer calculation and its block inputs. |
| [Finding](#finding) | [R1457 v1](Yin_R_G1457_v1.md#finding) | I checked the scope of the earlier binomial estimates in the prime selection review. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection covers the record argument and R1890. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | I confirmed the selection of the label and size estimates. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | I confirmed the selected primitive alternatives and subdirect argument. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | I confirmed the separate adoption of the classical exclusion. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | I confirmed the selection of the independent factors in (1). |
| [Finding](#finding) | [C926 v29 decision](../../claims/Yin_C_G0926_v29.md#decision-row-support-and-norm) | I confirmed the selected proof includes the block argument. |
| [Finding](#finding) | [C241 v1 decision](../../claims/Yin_C_G0241_v1.md#decision-complete-retained-proof-adoption) | I confirmed the selected argument includes the lifting section reviewed in R519. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | I confirmed that the selected proof includes the elementary prime estimates. |
