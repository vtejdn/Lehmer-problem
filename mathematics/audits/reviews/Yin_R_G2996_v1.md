---
author: Yin
---

# Exponential bounds for the widths and logarithmic lengths in C1004 v18

## Finding

I found no unresolved mathematical gap in the full proof of [C1004 v18](../../claims/Yin_C_G1004_v18.md#statement), including (4) and (5) on the stated subsequence.
For fixed $r,h$ the same $L,b,C$ work in (2) at every measure $H$.
The exponential bound controls the degree and $\log\ell(F_i)$.
Exponentiating the latter estimate gives a doubly exponential upper bound for $\ell(F_i)$.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-31T00:55 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I reviewed the entire working file with SHA-256 `B78EB360A324F1431AFA856EE1470471AEF94E799A038E5CA42652327A685009`.
The assignment supplied earlier adoption notices and the points to test.
I formed my initial findings from v18 and the relevant mathematical arguments with assessment histories withheld, then compared the selected decisions, local source evidence and prior findings at their actual scopes.
I used no development dialogue or author defense.
The mathematical bodies of C1004 v10, v11, v12, v14 and v16 before the assessment histories, with one final newline, match the respective candidate hashes in R2985, R2986, R2987, R2991 and R2993.

### Both endpoints and the moving initial index

Reversal preserves $H$, degree and multiplicities when $P(0)\ne0$.
In particular $1\le |P(0)|,|[z^N]P|\le e^H$ and the reciprocal roots $\beta$ satisfy $\sum\log^+|\beta|=H-\log|P(0)|$.
Each squarefree layer belongs to a primitive integral divisor of the reversal, of measure at most $H$.
For a layer of size $n\ge2$ and leading coefficient $a$, its ordered distance product is at least $|a|^{2-2n}\ge e^{-2NH}$ by the nonzero integer discriminant.
A singleton has empty distance product one.
Reflection costs at most another $2NH$ in the negative logarithm of that product.
For $\rho=1-1/N$ the diagonal cost is at most $N\log N$ and smoothing costs at most $N^2|\log\rho|$.
Cauchy–Schwarz across at most $l$ layers gives the displayed energy bound in v18, which is $O_l(N\log N)$.
The logarithm of the circle maximum is at most $H+N|\log\rho|/2$ plus the square root of this energy times $\sqrt{-\log(1-\rho)}$.
Coefficient extraction adds at most $\log(N+1)$, giving $\log\ell(P)=O_l(\sqrt N\log N)=o(N)$.
Restoring exterior powers at each fixed $j>0$ costs at most $2jHe^{jH}=O(N^{o(1)})$.
Thus every fixed window of $\theta P/P$ has coefficients bounded by $N^{1/2+o(1)}$.

For each Euler iterate of $P$, the normalized logarithmic derivative has bounded half moment even with repeated or zero roots.
The inside and outside averages in C904 v337 each use a function of positive real part with value one at zero, so the real part of its principal square root controls the boundary half moment by Fatou's lemma.
Telescoping the iterates and using the size of the operator gives the $O(\log N)$ positive logarithmic integral in v10.
In the Poisson formula the interior correction for $z^{-q}Y$ enters with a minus sign and can be dropped.
For a denominator root $x$ of modulus $s<1$ we have $2|w|\le e^{-H}\le s$.
The bound $|1-w/x|\ge1/2$ gives a correction at most $\log(1/s)+1-s^2\le3\log(1/s)$.
Their sum is at most $3H$ by reversal, and boundary roots have zero correction.
The Poisson density is at most three and the quotient is analytic on a neighborhood of the smaller disk.
Hence its maximum there is at most $N^{C_0}$ for a fixed exponent, and the coefficient at index $j$ costs at most a further $(2e^H)^j$.
The first occupied coefficient of $Y$ costs at most $e^H N^{C_0}$ regardless of $q$.
Each pivot multiplier in v10 is zero or a first occupied coefficient, so the fixed number of integral row operations preserves polynomial bounds and yields a nonzero exact equation.

Put $G_i=z^{-q}(\theta-q)^iY/P$.
The identity $G_{i+1}=\theta G_i+(\theta P/P)G_i$ gives the bound $N^{C_0+i/2+o(1)}$ on every fixed window, with the same $C_0$ for every fixed $i$ and window.
For $c=P(0)$ the series $P(cz)/c$ has constant term one and integral coefficient $c^{j-1}[z^j]P$ at every $j\ge1$.
The series $c^{-q}Y(cz)$ starts at $q$ and has integral coefficient $c^j[z^{q+j}]Y$ at $q+j$ for $j\ge0$.
The new quotient is $cG_i(cz)$, so the factor at $j$ is $c^{j+1}$ even for unbounded $q$.
This costs $N^{o(1)}$ at each fixed cutoff.
In v11 the scale $\sigma>1/2$ provides a factor $O(N^{-\delta})$ per substitution for terms at or above the dominant index.
With dominant index $j$, the shifted columns fill at least a fraction $1/(2(j+1))$ of the matrix.
Compactness gives a uniform nonzero completion determinant, so choosing the iteration count first makes the exponent of each full integer minor negative.
The proof chooses a sufficiently late member separately for each cutoff, with fixed column count and one polynomial bound on the resulting lower order competitor.
Thus the factors from $c$ require no estimate uniform in a growing window.
On coefficient degrees at most $d$, the maps $A(z)\mapsto A(cz)$ and $A(z)\mapsto c^d A(z/c)$ preserve integral polynomial bounds.
Since $\theta$ commutes with substitution and nonzero scalar multiples preserve orders of vanishing, the excess order is unchanged in both directions.
The possible distortion in the coefficient norm ratios is at most $|c|^d=N^{o(1)}$.
This preserves minimality over all further subsequences and returns the estimate of v11 to the original variable before taking a normalized leading coefficient limit.
The argument applies anew at the other endpoint with the leading coefficient as $c$.

### Separation and the sum of orders

Let $t\le r$ be the least exact order along subsequences with any fixed degree and polynomial size bounds as in v12.
Reversal sends $\theta$ to $N-\theta$ and preserves this minimum.
Every successive nonzero output has degree at most $N+O(1)$ and is a bounded product of the allowed operators applied to the original input at that end.
Thus centering by its order at zero preserves polynomial bounds and the preceding estimates apply.
In right division, clearing a common left denominator makes the remainder output a polynomial operator applied to the initial residual up to sign.
Its excess order still tends to infinity, so a recurrent nonzero remainder would contradict initial minimality.
Each division lowers the available order, and the final annihilating product has order exactly $t$ by exact minimality.

The two products in the same variable are eventually proportional since eliminating their leading terms would otherwise lower $t$.
Differentiating a coefficient in normalized composition introduces a factor $1/N$.
The vanishing minors therefore pass to the two limiting symbols with nonzero leading coefficients.
After reflection they give one multiset of size $t$ containing both zero and one.
At a point of multiplicity $s$, the orders $a,b$ preceding that point from the two ends satisfy $a+b=t-s$.
The spaces of dimensions $t-a,t-b$ give at least $s$ independent rows in the intersection.
Clearing both presentations by fixed size minors enlarges the support bounds by $O(1)$.
A dependence among the chosen rows would separate by intervals and yield a nonzero operator of order below $t$ killing the input.
The same separation after reducing $\theta T$ by the exact equation keeps differentiation within each group.
Consequently $s+1$ iterates of its row sum admit an equation of order at most $s$ by dependence of their coefficient vectors.
The extreme exponents of the product force both endpoint groups to survive.
Omitting zero groups can only decrease the sum of the remaining $s_i$, giving $\sum_i s_i\le t\le r$ with every $s_i<r$.
This excludes such a sequence at $r=1$.

By disjointness the content and the full power of $z$ dividing the multiplier divide each row.
Dividing by the common polynomial gcd preserves integrality and changes the support endpoints by bounded amounts.
Conjugation by the divisor preserves each order bound.
The reduced multiplier has logarithmic length $O(\log N)$ by its bounded degree and additivity of measure, so disjointness gives logarithmic length $o(N)$ for each reduced row.
At a root $x\ne0$ of that multiplier write the rows as $z^{n_i}B_i$ and take the last $j$ with $B_j(x)\ne0$, which exists by the gcd condition.
For $|x|_v>1$ the earlier terms divided by $x^{n_j}$ contribute a factor at most $|x|_v^{w-c_0N}$ apart from coefficient and summation costs, where $n_{i+1}-n_i\ge c_0N$ and $w=\max_i\deg B_i=o(N)$.
For $|x|_v\le1$ the direct coefficient estimate suffices.
Integrality gives zero additive cost at finite places and the archimedean weights sum to one.
The product formula for $B_j(x)$ gives $(c_0N-w)h_{\rm abs}(x)\le\log(k\max_i\ell(B_i))=o(N)$.
Thus the primitive factor measures tend uniformly to zero by bounded degree.
Finiteness at bounded degree and measure forces eventual zero measure, giving the monic cyclotomic $D_*$ up to the common sign, including the constant case.

### The relative error in (5)

The rational basis and rounding in v14 give fixed distinct vectors, a rationally independent limiting direction and shifts accurate to $O(1)$.
Removing the Laurent gcd $G$ including content, normalized to least exponent zero, keeps the radii $d_N=o(N)$ and leaves no common nonzero complex root.
The primitive diagonal has measure $\mu=H-m(G)\ge0$ since $m(D_*)=0$.
I checked the estimate in C345 v333 at fixed clipping level $1/2$ before its bounded measure specialization.
The clipped slow variation is $O(d_N)$ and each of the finitely many nonconstant modes after fixed Fejér approximation has frequency bounded below in modulus by a positive multiple of $N$.
This comparison is independent of the coefficient sizes.

For the diagonal loss, extraction in the fast coordinates costs $2^{\sum w_j}$ for fixed widths $w_j$, giving $\int\log A\le I+O(1)$ for the real coordinate maximum of v333.
The Gaussian integer cross-resultant in v332 is nonzero by the common zero exclusion after shifting the realified forms.
Its nonnegative logarithmic mean gives the energy bound $O(d_N(1+I))$.
The disjoint tents in the packing estimate have nonpositive cross terms, giving $\sum M_i^2=O(d_N(1+I))$ with $M_i=d_N r_i$ bounded below.
The enlarged disks have averaged zero mass $O(M_i)$ and $Nr_i$ tends uniformly to infinity.
The common real normalization and Jensen threshold counts then flag $O(M_i)$ grid intervals on each counting arc.
On the other intervals the separated limiting frequencies give uniformly invertible Vandermonde matrices, so freezing the coefficients preserves the derivative lower bounds on fixed subdivisions.
The real sublevel estimate controls their clipping loss, also for constant rows.
On the selected blocks of total length $O(M_i/N)$ the good points occupy at least three eighths of each block.
The second disk normalization and the bound $O(Nl')=O(M_i)$ on logarithmic phase growth give loss $O(M_i l')$ on a block of length $l'$ by Jensen and Harnack after removing the zeros.
The blocks together cost $O((d_N/N)(1+I))$, and the remaining intervals cost $O(1)$ at this fixed level.

It follows that $I\le\mu+O(1)+O(d_N/N)I$.
First absorb the last term to get $I=O(1+H)$.
Substitution back gives $I\le H-m(G)+O(1)+o(H+1)$, retaining coefficient one on $H$.
Fast coefficient extraction bounds the logarithmic mean of the largest primitive row by $I+O(1)$.
Restoring $G$ adds exactly $m(G)$ and shifts cost zero, which proves (5) without a boundedness hypothesis on $H$.

### Uniform descent and high multiplicities

For the prescribed $U$ each individual polynomial admits some positive integer $K$ in (6) by taking $D=1$ and one row $P/U$.
Failure of uniformity therefore gives a fixed $h$ and diverging individual minima at the least failing order $r$ across all $h$.
Divergence persists on every subsequence.
At actual order $u\ge1$ a nonzero root $x$ of multiplicity $m\ge u$ gives a leading term in $\theta^u P$ of order $m-u$ with multiplier $x^u m!/(m-u)!$ on its initial local coefficient.
The lower iterates vanish to higher order, forcing $A_u(x)=0$.
Order zero is impossible.
If $u<r$ recurs, the extra factors removed at threshold $u$ have at most $h$ distinct roots and multiplicities at most $r-1$.
Restoring them costs bounded degree and logarithmic length and contradicts divergence by the smaller order assertion.
The same reasoning applies to a smaller order equation with any other fixed degree bound.

The high multiplicities at nonzero points thus involve at most $h$ distinct roots in full conjugacy classes.
Their cyclotomic factors belong to a finite set depending only on $h$.
Each primitive nontorsion factor has degree at most $h$ and positive measure bounded below in terms of $h$ by finiteness for measure at most one.
The sum of their multiplicities is $O_h(H+1)$ by additivity, so restoring these factors and signed content costs $O_h(H+1)$ in degree and logarithmic length.
For $h=0$ there are no such roots.
The removed power of $z$ only shifts the rows.
For the removed product $V$, the rational function $\theta V/V$ has a constant contribution from that power and a term $m_x z/(z-x)$ for each distinct nonzero root $x$ of multiplicity $m_x$.
Clearing denominators after conjugation keeps coefficient degrees bounded independently of multiplicities.
At $r=1$ the residual polynomial is constant, settling that case.

For general $r$ take the residual $P_0$ of degree $N$ as a single row and restore all required factors outside $U$.
Both costs are at most $N+C_h(1+H)$ after enlarging $C_h$, since $\log\ell(P_0)\le N\log2+H$.
Taking the logarithm of this bound enlarged to at least one, dividing by $1+H$ and rounding up gives $K\le O_h(1)+\log(2+N)/(1+H)$.
Hence divergence forces $N\to\infty$ and $H=o(\log N)$.
Now (4) and (5) apply to $P_0$ with $m(P_0)\le H$.
Each row has measure $O(1+H)$ and the difference between the logarithmic maximum and its log modulus has integral $O(1+H)$ by nonnegativity of the row measure.
The triangle inequality gives (7).

The smaller orders have uniform bounds for every fixed coefficient degree, including the bounds obtained only on this subsequence.
There are finitely many rows, so the degrees of the $D_i$ stay bounded and the orders used by all $U_i$ lie in a fixed finite set.
We have $\log\ell(S_i)\le\log t_i+\max_j\log\ell(F_{ij})$ even if shifts overlap.
For nonzero integral $A$, removing any zero at the origin leaves the circle modulus unchanged and Jensen gives $\int|\log|A||=2\int\log^+|A|-m(A)\le2\log\ell(A)$.
Applying this to $S_i,D_i$ and using (7) bounds each pairwise difference of the logarithms of $|U_i|$ in $L^1$ by $e^{O(1+H)}$.
At a primitive root of each order only its own cyclotomic logarithm is singular.
Linear independence and compactness of the coefficient unit sphere bound the exponent differences by the same type of estimate.
The empty set requires no comparison.
For each factor the power determined by the minimum exponent divides every row and hence the nonzero sum $D_*P_0$.
The minimum exponent is therefore at most $\deg D_*+r-1$.
This controls every exponent and thus both $\deg U_i$ and $\log\ell(U_i)$ by $e^{O(1+H)}$.

Multiplying by the product of the $D_i$ uses $U_i\prod_{j\ne i}D_j$ on each block of $S_i$.
The multiplier on $P_0$ has bounded degree, the block count is at most $\sum_i s_i\le r$, and the added degree and logarithmic length costs fit in a single enlarged exponential.
Restoration therefore gives one fixed $K$ on the resulting subsequence, contradicting divergence regardless of how its constants depend on the limiting positions.

### Common multiplier and the integral

The uniform $K$ makes the set of possible monic cyclotomic products $D$ finite.
Take $L$ to be the least common multiple of the orders occurring in these products and the finite set of orders for $U$, using one for an empty union.
Every factor in $W=P/(U P_L)$ has multiplicity at most $r-1$.
Even at a shared root the multiplicity in $DW$ is at most $K+r-1$.
Since $1-z^L$ has simple roots, $b=K+r$ works for all $H$.
The quotient $(1-z^L)^b/(DW)$ is integral of degree at most $bL$ and measure zero, with length at most $2^{bL}$.
Distributing it over (6) preserves each nonzero block and yields (2) with the stated support count.
If nonzero multiplicities are bounded by $l$, restoring $P/P_L$ adds at most $lL$ in degree and $lL\log2$ in logarithmic length.
The product $(1-z^L)^b P$ has logarithmic length at most $\log r+e^{C(1+H)}$.
The negative part of $\log|1-z^L|$ has integral equal to that of its positive part and at most $\log 2$.
Division therefore adds at most $b\log 2$ to the upper bound, proving (3).

### Source scope and limits

I found no unresolved source issue for these uses.
I used Den09 v1, Section 1 for total measure and Smy08 v2, Sections 1 and 9 for the primitive height normalization, zero measure criterion and polynomial discriminant.
The local degree weights include the finite places, and the conversion is $m(P_x)=[\mathbb Q(x):\mathbb Q]h_{\rm abs}(x)$ for the primitive minimal polynomial.
I used Hun74, Lemma III.6.11 over the integers and the centered formula (1.2) and proof in Hay59, Part I, Section 1.2 for the boundary convention despite the defective electronic theorem display.
I accepted these inputs at the stated scopes from the local inspection records without reauditing the original publications.
The constants are existential and the fixed differential bounds remain hypotheses.
This finding gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of v18](../../claims/Yin_C_G1004_v18.md#origin) | I checked the change from the bounded measure argument to the quantitative assertion. |
| [Finding](#finding) | [C1004 v18](../../claims/Yin_C_G1004_v18.md#statement) | I checked the quantifiers, normalization, support count, logarithmic length and bounded multiplicity variant. |
| [Finding](#finding) | [Two endpoints](../../claims/Yin_C_G1004_v18.md#sublog) | I checked all estimates leading to (4) and (5), including the order sum and the relative error. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1004_v18.md#induction) | I checked the least failing order, diverging minima, high multiplicities, (6), (7) and reconstruction. |
| [Finding](#finding) | [Uniform multiplier](../../claims/Yin_C_G1004_v18.md#normalization) | I checked the common orders, division, restoration and the integral in (3). |
| [Finding](#finding) | [C1004 v10](../../claims/Yin_C_G1004_v10.md#statement) | I identified the original endpoint and measure restrictions on the estimates. |
| [Finding](#finding) | [C1004 v10 circle estimates](../../claims/Yin_C_G1004_v10.md#height) | I checked the half moment and Poisson comparison on the shrinking disk. |
| [Finding](#finding) | [C1004 v10 recursion](../../claims/Yin_C_G1004_v10.md#centered) | I checked the fixed window bounds with one initial exponent. |
| [Finding](#finding) | [C1004 v10 pivots](../../claims/Yin_C_G1004_v10.md#elimination) | I checked the integral exact equation and polynomial size after each step. |
| [Finding](#finding) | [C1004 v11](../../claims/Yin_C_G1004_v11.md#statement) | I checked the transformed series, lower order exclusion and return of the norm estimate. |
| [Finding](#finding) | [C1004 v11 scale](../../claims/Yin_C_G1004_v11.md#scale) | I checked strict dominance under a violation by a fixed exponent. |
| [Finding](#finding) | [C1004 v11 iteration](../../claims/Yin_C_G1004_v11.md#iteration) | I checked the centered product rule and decay through fixed iteration. |
| [Finding](#finding) | [C1004 v11 minors](../../claims/Yin_C_G1004_v11.md#minors) | I checked determinant completion and integrality at each fixed cutoff. |
| [Finding](#finding) | [C1004 v11 subsequence](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the common polynomial bound on competitors and the original leading limit. |
| [Finding](#finding) | [C1004 v12](../../claims/Yin_C_G1004_v12.md#statement) | I checked the precise order sum and the hypotheses requiring extension. |
| [Finding](#finding) | [C1004 v12 minima](../../claims/Yin_C_G1004_v12.md#operators) | I checked bounded rational presentations, proportionality and reversal. |
| [Finding](#finding) | [C1004 v12 division](../../claims/Yin_C_G1004_v12.md#factor) | I checked the moving indices, right remainders and final total order at each end. |
| [Finding](#finding) | [C1004 v12 limits](../../claims/Yin_C_G1004_v12.md#symbols) | I checked normalized composition and the common multiset including repeated indices. |
| [Finding](#finding) | [C1004 v12 intersections](../../claims/Yin_C_G1004_v12.md#spaces) | I checked dimensions, clearance of both expressions and support bounds. |
| [Finding](#finding) | [C1004 v12 basis](../../claims/Yin_C_G1004_v12.md#basis) | I checked independence, differentiation, retention of endpoints and individual equations. |
| [Finding](#finding) | [C1004 v14 endpoints](../../claims/Yin_C_G1004_v14.md#bounds) | I checked the two discriminant costs and rescaling with growing measure. |
| [Finding](#finding) | [C1004 v14 product formula](../../claims/Yin_C_G1004_v14.md#multiplier) | I checked common division, all absolute values and eventual zero measure. |
| [Finding](#finding) | [C1004 v14 integral rows](../../claims/Yin_C_G1004_v14.md#rows) | I checked the rounded shifts, Laurent gcd and restoration of its exact measure. |
| [Finding](#finding) | [C1004 v16 context](../../claims/Yin_C_G1004_v16.md#statement) | I compared the former uniformity hypotheses and the prescribed removal of roots. |
| [Finding](#finding) | [C1004 v16 conjugation](../../claims/Yin_C_G1004_v16.md#preparation) | I checked degree control through logarithmic derivatives with arbitrary multiplicities. |
| [Finding](#finding) | [C1004 v16 comparison](../../claims/Yin_C_G1004_v16.md#comparison) | I checked independence of the logarithms, minimum exponents and reassembly. |
| [Finding](#finding) | [C345 v333 model](../../claims/Yin_C_G0345_v333.md#model) | I checked primitive Laurent rows, independent directions and separated frequencies. |
| [Finding](#finding) | [C345 v333 clipped means](../../claims/Yin_C_G0345_v333.md#clipped) | I checked the variation and finite Fourier comparison at fixed level. |
| [Finding](#finding) | [C345 v333 diagonal](../../claims/Yin_C_G0345_v333.md#diagonal) | I checked the loss estimate before boundedness, absorption and fast coefficient extraction. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the two positive real part averages for roots with multiplicity. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the Fourier formula for linear factors through the circle boundary. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#moments) | I checked reflected distances, smoothing and the exterior power correction. |
| [Finding](#finding) | [C345 v332 energy](../../claims/Yin_C_G0345_v332.md#curvature) | I checked realification and the nonzero cross-resultant with the independent mean. |
| [Finding](#finding) | [C345 v332 cover](../../claims/Yin_C_G0345_v332.md#packing) | I checked the quadratic sum and local mass bounds. |
| [Finding](#finding) | [C345 v332 normalization](../../claims/Yin_C_G0345_v332.md#green) | I checked the Green potential estimate on both disk scales. |
| [Finding](#finding) | [C345 v332 thresholds](../../claims/Yin_C_G0345_v332.md#charts) | I checked the common anchor, threshold counts and normalized derivative bounds. |
| [Finding](#finding) | [C345 v332 blocks](../../claims/Yin_C_G0345_v332.md#blocks) | I checked the marked fractions, second disk and logarithmic cost per block. |
| [Finding](#finding) | [C345 v327](../../claims/Yin_C_G0345_v327.md#quadrature) | I checked the count of monotonicity pieces for a clipped quotient. |
| [Finding](#finding) | [C345 v324](../../claims/Yin_C_G0345_v324.md#orders) | I checked the real divided difference estimate used on the separated frequencies. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient, Haar probability and Laurent shifts. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant with the full leading coefficient power. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked all local weights, primitive minimal polynomials and zero measure with multiplicity. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma for integral factors and common division. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Jensen’s formula with interior multiplicities and boundary zeros. |
| [Finding](#finding) | [R2985](Yin_R_G2985_v1.md#finding) | I compared the moving coefficient, recursion and elimination checks at their original scope. |
| [Finding](#finding) | [R2986](Yin_R_G2986_v1.md#finding) | I compared the fixed cutoff and lower order competitor checks. |
| [Finding](#finding) | [R2987](Yin_R_G2987_v1.md#finding) | I compared the two minima, limiting indices and group order checks. |
| [Finding](#finding) | [R2991](Yin_R_G2991_v1.md#finding) | I compared the general endpoint, multiplier and primitive row checks at bounded measure. |
| [Finding](#finding) | [R2993](Yin_R_G2993_v1.md#finding) | I compared the least order and cyclotomic multiplicity arguments at bounded measure. |
| [Finding](#finding) | [R562 v333](Yin_R_G0562_v333.md#arbitrary-interval-mahler-gap-review) | I compared the fixed clipping estimate through the inequality preceding absorption. |
