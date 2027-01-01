---
author: Yin
---

# Frobenius on the coefficient field and the discriminant of one block in C933 v256

## Finding

At 2027-01-01T22:49 UTC I found **no mathematical gap** in the [statement of C933 v256](../../claims/Yin_C_G0933_v256.md#statement) or its full argument, including (1) through (17), the examples and the stated limits.
I checked the entire working file of 33,534 bytes with SHA-256 `B01395DAE6A5475C56E0407EAF004BCA30CE1B700B901F73039306ADB4C8BFAB`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed locator, digest, scope, questions to check and research setting.
I formed initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then checked the relevant input decisions, review evidence and local sources.
I used no development dialogue or separate defense.
This finding concerns the intermediate proof alone and makes no Task decision.

### Record hypotheses and the two orders

The logarithm is natural and the measure includes the log modulus of the leading coefficient.
Removing powers of the variable before applying centered Jensen gives the stated root sum with multiplicities, including circle zeros by logarithmic integrability.
Bounded degree and multiplicative measure at most two bound every coefficient by twice the corresponding binomial coefficient, so shrinking records have degrees tending to infinity.
Eventually the extreme coefficients have modulus one since a zero root is removable and the absolute constant coefficient is at most the multiplicative measure.
Additivity and nonnegativity on integer factors exclude reducibility by strict decrease.
Positive measure excludes torsion and the strict Smyth threshold eventually gives reciprocity.

For any $q\ge1$ put $M=\mathbb Q(\alpha^q)$ and $\gamma=N_{L/M}\alpha$.
The extensions of each embedding of $M$ give equal moduli on $\alpha$, so their positive logarithmic parts sum to the positive logarithmic part for its norm.
Thus $\mu=[M:\mathbb Q(\gamma)]m(P_\gamma)$ for the minimal polynomial $P_\gamma$.
A proper $M$ gives a lower degree unit of positive measure at most $\mu$, contradicting strict decrease even at equality.
This proves degree preservation for every power on the same tail.

Both the full blocks and, in the oriented case, the entire halves give transitive partitions.
The stabilizer of the chosen part fixes exactly its coefficient field and contains the stabilizer of the chosen root by uniqueness of the part containing it.
The indices give $K\subseteq L$, $[L:K]=n$ and $d=ns$.
Since $\mathbb Q(\alpha^q)=L$, the $n$ extensions over each embedding of $K$ remain distinct on $\alpha^q$ and give precisely the roots of the corresponding image of $R_q$.
Its coefficients are integral by symmetry.
The rational minimal polynomials for the two coordinates have measures $\mu$ and $p\mu$, so irreducibility makes them coprime.
Every powered difference divided by the original difference is a nonzero algebraic integer by the geometric sum and degree preservation.
The product over ordered pairs gives the discriminant ratio in absolute value, and the norm gives $G_q\ge0$, with $G_1=0$.

Counting both embeddings of a complex pair makes replacement by the two real rows scaled by $\sqrt2$ unitary.
Monic division and independence give a free power basis of each order over $\mathcal O_K$.
Its embedding matrix uses $n$ integral basis determinants and one Vandermonde determinant for each of the $s$ embeddings.
Squaring the modulus gives $|\operatorname{disc}K|^n$ times the product of the absolute relative discriminants, hence (8).
Embedding means are unchanged on passing to a common extension by the constant extension count.

The elementary symmetric identities in the formal roots give coefficientwise Frobenius modulo $p$, including the signs at two.
Consequently evaluation at the second generator after Frobenius on coefficients kills the first defining relation in the reduced second order.
This gives $\Theta$ even for a nonreduced residue algebra.
Varying the second coordinate alone makes each difference map onto, giving the indices $p^d$ and $p^s$.
In power basis coordinates the first graph condition is exactly $n$ separate coefficient conditions, explaining the factor $p^{ns}$ for repeated bases.
The two volumes in (8) and the first index give (9), and the second gives $\operatorname{vol}\Gamma=(p\rho)^s$ and $B(\Gamma)=0$.
Both generators are units of their orders by their integer minimal polynomials.
The reduced map respects their inverses, so $S$ preserves $\Lambda$ in both directions and $S^j\Gamma\subseteq\Lambda$ for every integer $j$.

### Column volumes and the minimum

Shifting all exponents by the same integer preserves absolute determinant by the lattice automorphism.
The common scaling $C_T$ has log determinant $-T(\mu+p\mu)$ since each embedding contributes $-T\log\max(1,|z|)$ for its eigenvalue $z$.
It preserves the real space and leaves each multiplier in $C_TS^i$ of modulus at most one for $0\le i\le T$.
There are $n$ extensions of each coefficient embedding, giving squared operator norm at most $n$ from the coefficient metric.
The induced rank $r_j$ volume factor is at most $n^{r_j/2}$, also after orthogonal projection away from earlier columns.
The rational basis generates a finite index subgroup of $\Lambda$.
Its log volume therefore lies between (9) and $T\eta+d\log n+\sum_j r_j\lambda(J_j)$, giving (4) since the ranks sum to $2d$.

At each positive rank the nonzero basis wedges lie in a discrete exterior lattice and their lengths are the covolumes.
A bounded ball containing one such wedge contains only finitely many possible lengths.
Taking the minimum over ranks proves attainment and the full lattice gives $B_*\ge0$.
For a primitive kernel of rank $r-k$ in a minimizing $J$, a basis extension and orthogonal projection divide its volume out of $\operatorname{vol}J$.
Its volume is at least $\exp((r-k)\lambda)$ by minimality, including the zero kernel with volume one.
The quotient volume is consequently at most $\exp(k\lambda)$ as in (10).

The union of the increasing rational spans $V_i$ is stable under polynomials in $S$.
The identity $Af+Bg=1$ gives $B(S)g(S)$ acting by one on the first coordinate and zero on the second, and $A(S)f(S)$ gives the complementary projection.
Nonzero projections of $V$ supply a nonzero vector on each axis in the union, even if they come from different elements of $V$.
For either generator $\beta$, the rational span of the powers applied to a nonzero coordinate $v$ is $v\mathbb Q[\beta]=L$.
A stationary step would be invariant since $SV_i\subseteq V_{i+1}$, so each step before completion increases dimension and $T\le2d-1$.

The image of $J$ in $V_{i+1}/V_i$ under $S^i$ is torsion free and spans the quotient, so the kernel is primitive and the image has rank $k_i$.
Lifts of its basis add exactly the new independent columns and lie after iteration in $\Lambda$.
The earlier scaled columns span $C_T(V_i\otimes_{\mathbb Q}\mathbb R)$.
Projection perpendicular to this space kills the image of the whole real kernel span, allowing each lift to be replaced in the estimate by its orthogonal quotient representative in the coefficient space.
The resulting map still has norm at most $\sqrt n$.
The factors $n^{k_i/2}\exp(k_i\lambda)$ multiply to $n^d\exp(2d\lambda)$.
Undoing the scaling costs $T\eta$, giving (1) by $T/d\le2$.
This uses independence of the selected quotient columns only.

### Axes and ramification

For bijective Frobenius both intersections are $p\mathcal O_K$, so an axis minimizer and its opposite copy give an orthogonal sum with the same slope and both projections nonzero.
Unramified reduction gives a product of finite fields and hence this bijectivity.
For arbitrary $p$ the map $x\mapsto\bar x^p$ has image of size $p^t$, giving the first index, and the second index is $p^s$.
The first kernel is the ideal with exponents $\lceil e_{\mathfrak p}/p\rceil$ above $p$ and zero elsewhere.
Its norm gives (11) since $\sum e_{\mathfrak p} f_{\mathfrak p}=s$.
In the cubic example a rational root is impossible and $3\operatorname{ord}_{\mathfrak p}\sqrt[3]{3}=e_{\mathfrak p}$ forces a single prime with $e=3,f=1$.
This gives indices $3$ and $27$ solely for the test field.

For either axis the identification with its coefficient ideal $\mathfrak b$ is isometric on $J$.
The direct sum with $n$ powers of $\alpha^p$ has index $p^{nu}$ in $\mathcal A_p$ and is stable under forward multiplication by $\alpha^p$ by monic reduction over $\mathcal O_K$.
The nonzero span generates $L$ under these powers.
The same primitive kernels now supply $d$ independent columns by exponent $d-1$ with log volume at most $(d-1)p\mu+(d/2)\log n+d\lambda$.
Comparing with (8) plus $nu\log p$ gives exactly (12), including the full $G_p$ and the coefficient $2u/s-1$ of $\log p$.
Since $u\ge t$, the stated loss suffices and vanishes for $2t\ge s$, in particular for $p=2$.
When $2t<s$, the first axis leaves the negative term $(2t/s-1)\log p$ in (12) and the need for the loss in (1) remains unresolved.

### The scaled copy of a field

The two integrality conditions are additive and stable under $\mathcal O_H$ since $\phi$ carries algebraic integers to algebraic integers.
Common denominators for $a,b$ give the lower inclusion of a nonzero integer multiple of $\mathcal O_H$ in $I$.
A denominator for $a^{-1}$ bounds $I$ above by a rational multiple of $\mathcal O_H$ by intersection with $H$.
This proves the fractional ideal assertion.
For each prime of $H$, extension multiplies its exponents by the ramification indices and its residue field sizes are raised to the respective residue degrees.
The degree sum thus gives $(\mathrm NI)^h$ for the extended absolute norm, including negative exponents.
Transport by $\phi$ preserves the absolute norm and $[K:\phi(H)]=h$.
Both scaled extensions are nonzero integral ideals, giving the two formulas for $A_0,B_0$ and their lower bound one.

The squared embedding determinant for a basis of $I$ is $|\operatorname{disc}H|(\mathrm NI)^2$ by clearing denominators and applying the integral index formula.
Each row at $\theta$ is copied $h$ times in each coordinate, with the two sets of multipliers indexed respectively by $\tau|_H=\theta$ and $\tau\phi=\theta$.
Taking the Gram determinant gives (13), including both members of each complex pair.
The geometric mean of the $2h$ positive squared moduli in each row group gives a product lower bound $(2h)^r|N_{K/\mathbb Q}(ab)|^{1/h}$ for the row weights.
Combining with $(\mathrm NI)^2$ yields (14).

At an unramified prime, decomposition into finite residue fields followed by scalar extension splits the reduction of $\mathcal O_K$ into $s$ geometric coordinates.
For each prime of $K$, conjugating a prime above it to the fixed prime of $N$ realizes one residue embedding.
Left composition with powers of its Frobenius $F$ realizes the other embeddings of that finite field.
The degree sum counts $s$ such maps, hence each occurs exactly once among the $s$ embeddings of $K$.
The same reasoning gives $r$ labels for $H$.
This counting also follows for $N$ itself, so the Frobenius lift there is unique.
It requires unramifiedness in $N$ and imposes no condition on ramification in $L$.

The index $[I:\mathfrak q I]=\mathrm N\mathfrak q$ provides a nonzero class at each $\mathfrak q$ above $p$.
The Chinese remainder multipliers combine these classes into $z\in I$ with exactly the orders of $I$ there.
Therefore $zu\in pI$ for $u\in\mathcal O_H$ forces $u\in p\mathcal O_H$ by the local orders, and the two quotients of size $p^r$ are identified.
The congruence is linear over $\mathbb F_p$ and factors through $I/pI$, so the index in $J_0$ is $p^{r-c}$.
On $x=zu$ the first entry reduces at $F\tau$ and the second at $\tau$, because $\overline{\tau(y)}^p=\overline{(F\tau)(y)}$ for integral $y$.
Extending this linear map to the algebraic closure permutes input coordinates as in (15) and leaves the new scalars unchanged.

A uniform $\gamma$ restricts uniformly to the embeddings $\tau$ of $K$.
The equality $(F\tau)|_H=\tau\phi$ is equivalent to $(\gamma^{-1}F\gamma)|_H=\phi$.
The prime transported by $\gamma^{-1}$ is uniform by transitivity and equal stabilizer sizes, giving exactly $sw$ coincidences.
The $r-c$ independent rows have support on at most $2(r-c)$ columns.
Outside that support every row vanishes in the given column.
Each missing column occurs as a left label $h$ times, and only coincident labels can cancel a nonzero left multiplier there.
This forces at least $\max(0,h(2c-r)-sw)$ zero left multipliers, including the extreme ranks $c=0,r$.
The permutation by $F$ counts each prime of $K$ with multiplicity $f_{\mathfrak p}$.
Local generation by $z$ identifies positive order of $az$ there with positive order of $aI\mathcal O_K$.
Each such prime contributes at least $f_{\mathfrak p}\log p$ to $\log A_0$.
This proves (16) using $B_0\ge1$.
The squared volume of $J$ is at least $p^{2(r-c)}$ times (14) since $J$ has full rank in $J_0\cap\Gamma$.
After division of its logarithm by $r$, the excess over $A_H-\log 2$ in $B(J)$ is bounded by $(2c/r-1)\log p-\log(A_0B_0)/s$, hence by $w\log p$.

### Products, averaging and automorphisms

Each of the two sets of embeddings of $K$ has $h$ members.
Extension to $L$ gives the indicated factorizations of $Q_p$ and $\phi Q_1$, each of degree $D=hn$.
Coprimality of the rational minimal polynomials separates the two lists even when the embedding sets overlap.
For each $j$ restricting to the inclusion, $gj$ restricts to $\phi$ precisely on the defining event for $w$.
In the unramified case of C933 v234 (2) with $a=k=1$, a hit from $j$ to $i$ gives congruent coefficients of $R_{j,p}$ and $R_{i,1}$ at that prime.
Evaluation on the $n$ integral roots gives resultant valuation at least $n$ with $v(p)=1$.
The other finite contributions are nonnegative, and equal local degrees in $N$ give the uniform prime average.
Thus the mean log resultant divided by $n$ is at least $M_{p,1}(i,j)\log p$.
The product resultant has normalization $n/D=1/h$ on this sum and the probabilities sum to $hw$, proving the second part of (2).

The order over $H$ is contained in the one over $K$ with full rank $d$, so its log volume exceeds the latter by $\log I_{H,q}$.
Subtracting the formulas (8) and using $D/n=h$ gives $E_{H,q}=E_R-G_q-A_H-2\log I_{H,q}/d$.
The squared Vandermonde determinant on the combined list contains the two absolute discriminants and the squared absolute resultant.
The Gram matrix is positive definite by distinctness, so its determinant is at most the product of its diagonal entries.
The mean measures are $\mu/r$ and $p\mu/r$ by extension counts, also after composition with $\phi$.
The row bound after dividing the mean logarithm by $2D$ gives

$$
\frac{E_{H,1}+E_{H,p}}2
\ge \mathcal L-\log 2-\frac{(2D-1)\eta}{d}.
$$

Equation (17) thus gives the positive signs of both index terms and $G_p/2$ in (3).
For each allowed field graph, (2) bounds $B(J_j)$ by the first three terms of (3).
The weights $r_j/(2d)$ sum to one and their weighted mean of $2d/r_j-1$ is $\#\mathcal J-1\le T$.
This proves dominance over (4) even for different subfields and embeddings.

For $H=K$ and $a=b=1$ the volume inequality is equality since every row weight is two.
The equations identify coordinates along cycles of the permutation $F\tau\mapsto\tau\phi$, giving one free scalar per cycle in every characteristic.
The index then gives $B(J)=(2c/s-1)\log p-\log 2$.
The $sw$ fixed points and the other cycles of length at least two give $2c-s\le sw$, including both stated endpoint cases.

### Rational graphs and the rank obstruction

Clearing denominators by $m$ gives $pm\mathcal O_K\subseteq D_U$ since both sides of the congruence then vanish.
Additivity modulo $p$ makes $D_U$ a full sublattice.
The graph is injectively parametrized by the first coordinate, and its Gram operator $\mathrm{Id}+U^*U$ is positive definite even for singular $U$.
Its volume factor times the index and $\rho^{s/2}$ gives (5) with cancellation of $\log\rho$.
Condition (6) makes $B(J_U)$ the logarithm of a quotient tending to infinity.
Since $\eta$ stays bounded and $G_p\ge0$, (1) proves the stated sufficient implication.

The arithmetic and geometric mean bound on squared moduli gives length at least $\sqrt{s}$ for nonzero integers of $K$.
Conjugating the embedding coordinates converts the trace pairing into the real Euclidean pairing without changing length.
The inverse trace matrix constructs the dual basis in $K$ before this conjugation.
For a nonzero trace dual element $y$ the integral pairing matrix for multiplication by $y$ has nonzero determinant $\operatorname{disc}K\cdot N_{K/\mathbb Q}y$.
Hence $|N_{K/\mathbb Q}y|\ge\rho^{-s}$ and the dual length is at least $\sqrt s/\rho$.
The inclusions between $p\mathcal O_K^2$, $\Gamma$ and $\mathcal O_K^2$ and the inverse scaling on the dual give the same lower bound $\sqrt{s/(p\rho)}$ for both scaled minima.

The scaled ambient covolume is one and the scaled sublattice has volume $\exp(-rB(J)/2)<1$.
Saturation preserves rank and decreases volume weakly, excluding full rank.
The orthogonal quotient has reciprocal volume to the saturation, so its dual in the perpendicular space has the saturation's volume and rank $2s-r$.
Both ranks are positive.
In either rank $k$ the open unit cube has volume greater than the lattice covolume.
The average translate count exceeds one, so two points give a nonzero lattice difference of squared length strictly below $k$.
Comparison with the common lower bound proves both strict inequalities in (7).

The index formula of C933 v234 gives $\log(s/(p\rho))=E(P)-E_R+2\log I/d-\log p$ with $I=[\mathcal O_K[\alpha]:\mathbb Z[\alpha]]\ge1$.
The strict record satisfies every hypothesis of C933 v245 (1) for $\mu\le1$ and its ordered discriminant product is $|\operatorname{disc}P|$.
For $E_R\le C$ and $p\mu=O(1)$ the ratio of this logarithm to $\log(1/\mu)$ is at least $c_*\mu^{-1/3}-1-O(1)/\log(1/\mu)$, proving the claimed growth.

### Evidence and limits

I found the source evidence adequate for these uses.
I checked the cited local source inspections at the passages bound below and read the indicated statements directly in Sut21c, Sut21d and Nay18.
I accepted the established inputs at statement and applicability scope without a fresh audit of the original proofs.
The cited Stacks results supply the degree sum and residue action.
The embedding count and the estimate for vanishing columns are local deductions.

I compared the UTF-8 text before assessment history with LF endings and a single terminal LF to the earlier candidate digests.
C933 v4, v35, v234 and v245 match R1818, R1890, R2901 and R2921 respectively.
C933 v253 matches both R3468 and R3469, and C926 v1 matches R2462.
C926 v9 has a different body digest from the working revision in R1606.
I checked the two indices directly from the present maps and make no claim of byte identity there.
I used prior findings for the scopes of the established inputs and checked every application in v256 independently.
This review does not repeat all transitive proofs of those earlier claims.

In the opening comparison, C933 v253 (7) at $q=1$ has error at most $4\mu$ for each selected set of size at least two, hence gives the cited positive lower limit.
The numerical assignment in v234 omits arithmetic realization.
For an integral numerator coprime to the precise reduced denominator $R$, the product of the absolute derivative values equals the absolute discriminant and the numerator product has nonnegative mean log modulus by its resultant norm.
The geometric mean over embeddings of the sums of absolute residues is therefore at least $\exp(E_R)$ by the arithmetic and geometric mean inequality.
This gives the stated restriction with that denominator and leaves cancellation and additional factors outside its scope.
The dominance comparison addresses the specified scaled field graphs.
Arbitrary rational subspaces, extra determinant divisibility, existence of maps satisfying (6) and divergence of $B_*$ remain open here.
The argument supplies neither outcome of the unrestricted Lehmer contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v256 statement](../../claims/Yin_C_G0933_v256.md#statement) | I checked the full hypotheses, quantifiers, normalizations and all conclusions (1) through (7). |
| [Finding](#finding) | [Question for integral coefficients](../../claims/Yin_C_G0933_v256.md#origin) | I checked the two deficit comparisons, the numerical scope and the repeated basis cost. |
| [Finding](#finding) | [Orders and congruence](../../claims/Yin_C_G0933_v256.md#orders) | I checked power degrees, the coefficient map, both indices, volumes (8) and (9) and invariance for all exponents. |
| [Finding](#finding) | [Exponent cost](../../claims/Yin_C_G0933_v256.md#columns) | I checked the common shift, determinant scaling, block volumes and the rational basis condition in (4). |
| [Finding](#finding) | [Minimum slope](../../claims/Yin_C_G0933_v256.md#minimum) | I checked attainment, (10), both polynomial projections, successive kernels and the projected volume bound. |
| [Finding](#finding) | [Axis minima](../../claims/Yin_C_G0933_v256.md#axes) | I checked both intersections, (11), the one-order calculation (12), the loss, the prime two and the cubic example. |
| [Finding](#finding) | [Scaled ideals](../../claims/Yin_C_G0933_v256.md#ideals) | I checked the fractional ideal, its two extensions, the Gram weights and (13) and (14). |
| [Finding](#finding) | [Reduced congruence](../../claims/Yin_C_G0933_v256.md#reduction) | I checked the residue labels, local generator, linear extension, coincidence count and norm charge in (15) and (16). |
| [Finding](#finding) | [Products of conjugates](../../claims/Yin_C_G0933_v256.md#grouping) | I checked both orientations, the normalization of the resultant, (17), the row bound and the weighted comparison. |
| [Finding](#finding) | [Automorphisms](../../claims/Yin_C_G0933_v256.md#cycles) | I checked the permutation, its cycles, the exact volume and both fixed point extremes. |
| [Finding](#finding) | [Rational graphs](../../claims/Yin_C_G0933_v256.md#lifts) | I checked the congruence domain, positive Gram determinant, (5) and the sufficiency of (6). |
| [Finding](#finding) | [Rank and corank](../../claims/Yin_C_G0933_v256.md#ranks) | I checked the two minima, saturation, annihilator volume, strict cube estimate and growth in (7). |
| [Finding](#finding) | [Scope of the conclusions](../../claims/Yin_C_G0933_v256.md#limits) | I checked which subspaces, prime conditions and residue consequences are covered. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum through degree $d$ and the degree argument for all positive powers. |
| [Finding](#finding) | [Blocks and notation](../../claims/Yin_C_G0933_v234.md#statement) | I checked the full block and oriented half choices, the embedding average and the direction of transport. |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_G0933_v234.md#index) | I checked the stabilizers and the positive index term in the deficit identity. |
| [Finding](#finding) | [Powers of factors](../../claims/Yin_C_G0933_v234.md#powers) | I checked the nonzero integral ratios giving $G_q\ge0$ and separation across distinct exponents. |
| [Finding](#finding) | [Local transport](../../claims/Yin_C_G0933_v234.md#local) | I checked the coefficient reduction at every prime and the unramified specialization $a=k=1$ of (2). |
| [Finding](#finding) | [Numerical comparison](../../claims/Yin_C_G0933_v234.md#formal) | I checked the exclusions from the scalar model cited in the opening question. |
| [Finding](#finding) | [Absolute residues](../../claims/Yin_C_G0933_v234.md#residues) | I checked coprimality, the exact denominator and the embedding mean of the sums. |
| [Finding](#finding) | [Full deficit](../../claims/Yin_C_G0933_v245.md#statement) | I applied (1) with its absolute constant to the squarefree unit polynomial $P$ of measure $0<\mu\le1$. |
| [Finding](#finding) | [Selected sets](../../claims/Yin_C_G0933_v253.md#records) | I checked the contextual lower limit at exponent one for two or more roots. |
| [Finding](#finding) | [Counting estimate](../../claims/Yin_C_G0933_v253.md#statement) | I matched the error and the positive constant in (7) to the opening comparison. |
| [Finding](#finding) | [Extension of ideals](../../claims/Yin_C_G0933_v4.md#weights) | I checked the ramification and residue degree multipliers under field extension. |
| [Finding](#finding) | [Slope conventions](../../claims/Yin_C_G0926_v1.md#filtration) | I checked exterior minima and primitive quotient volumes with the projection metric. |
| [Finding](#finding) | [Graph determinant](../../claims/Yin_C_G0926_v1.md#graph) | I checked the Gram calculation with the actual domain and covolume of v256. |
| [Finding](#finding) | [Duality and cubes](../../claims/Yin_C_G0926_v1.md#ranks) | I checked the annihilator and open cube argument using the new coefficient field minima. |
| [Finding](#finding) | [Axis index](../../claims/Yin_C_G0926_v9.md#scaled-lattice) | I checked the image count directly for the coefficient algebra, including singular Frobenius. |
| [Finding](#finding) | [Den09 Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 of arXiv 0905.0604v1 at the recorded probability and natural logarithm conventions. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the Jensen deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2), pages 3 and 4, including zeros on the bounding circle. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic specialization of Section 9 of arXiv math/0701397v2. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention of arXiv 2610.33631v1 for monic evaluation and multiplicativity. |
| [Finding](#finding) | [Mat96 Vandermonde](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 on pages 416 and 417 at multiplicity one throughout. |
| [Finding](#finding) | [Gra84 slopes](../literature/Gra84/Yin_U001.md#gra84-u001) | I checked the sign of the log covolume slope and the orthogonal quotient in Section 1. |
| [Finding](#finding) | [BGH21 valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime ideal orders and the absolute prime norm in Section 2 of arXiv 2108.09857v5. |
| [Finding](#finding) | [Stacks local algebra](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for the separable degree sum and Tags 09EC and 09ED for decomposition groups and residue Frobenius. |
| [Finding](#finding) | [Sut21d factorization](../literature/Sut21d/readme.md#edition) | I verified Lecture 3, Corollary 3.13 on page 4 for nonzero fractional ideals. |
| [Finding](#finding) | [Sut21c norm formulas](../../literature/pdf/Sut21c.pdf#page=4) | I verified Lecture 6, Propositions 6.6 and 6.7, Theorem 6.10 and Corollary 6.11 on pages 4 and 5 for principal ideals, products, primes and extension. |
| [Finding](#finding) | [Sut21c absolute norm](../../literature/pdf/Sut21c.pdf#page=7) | I verified Proposition 6.12 and Remark 6.13 on pages 7 and 8 for fractional ideal indices and the positive absolute norm. |
| [Finding](#finding) | [Nay18 determinant](../literature/Nay18/readme.md#edition) | I verified Theorem 1.1 on page 2 of arXiv 1704.05421v2 for singleton blocks of the positive definite row Gram matrix. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I used the stated continuation as assignment context only. |
| [Finding](#finding) | [Joint objective](../../tasks/Yin_T_G0002_v1.md#contract) | I matched the unrestricted measure convention and the scope left unresolved. |
| [Finding](#finding) | [Question cited in the introduction](../../strategies/Yin_S_G0104.md#moments) | I identified the cited topic by its heading only and used no strategy assertion as evidence. |
| [Finding](#finding) | [Full block action](../../claims/Yin_C_G0904_v314.md#fields) | I checked the identification of trace nodes with inverse pairs and invariance of the partition used in v234. |
| [Finding](#finding) | [Oriented alternative](../../claims/Yin_C_G0345_v274.md#statement) | I checked the conditional choice of the whole transitive partition into halves. |
| [Finding](#finding) | [Oriented stabilizers](../../claims/Yin_C_G0345_v274.md#fields) | I checked the inclusions and degree count for the selected half. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on page 169 in the reduction of v35. |
| [Finding](#finding) | [Symmetric expressions](../../claims/Yin_C_G0904_v244.md#digits) | I checked the universal congruence behind the coefficient map used through v234. |
| [Finding](#finding) | [Conjugating primes](../../claims/Yin_C_G0345_v728.md#weights) | I checked the uniform conjugation convention for the residue action in v234. |
| [Finding](#finding) | [Residue lifts](../../claims/Yin_C_G0345_v731.md#powers) | I checked the lift convention and used no odd-prime height bound. |
| [Finding](#finding) | [Local weights](../../claims/Yin_C_G0904_v313.md#places) | I checked the valuation normalization for the average in v234. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of strict records and the norm descent. |
| [Finding](#finding) | [R2901](Yin_R_G2901_v1.md#finding) | I checked prior coverage of the two partitions, the index, positive powers, transport and residue limitations. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked prior coverage of the uniform estimate in v245 (1) and the permitted measure range. |
| [Finding](#finding) | [R3468](Yin_R_G3468_v1.md#finding) | I checked the recorded specialization to selected roots in v253. |
| [Finding](#finding) | [R3469](Yin_R_G3469_v1.md#finding) | I checked the coverage of the limiting implication of v253 (7). |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked prior coverage of the norm conventions in v4. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | I checked prior coverage of the quotient metric, graph volumes and strict rank argument. |
| [Finding](#finding) | [R1606](Yin_R_G1606_v1.md#finding) | I read the earlier finding on the axes and checked the current count separately. |
