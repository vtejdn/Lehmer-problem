---
author: Yin
---

# Independent review of sparse multiples and reduced roots in a coset

## Finding

At 2027-01-01T11:55 UTC I found no mathematical gap in the full [C1028 v4 argument](../../claims/Yin_C_G1028_v4.md#statement) at working-file SHA-256 `FEDEE0D81FAF5E739E16D363360F8D610B6179E6356F06D0514122C464D29CC9`.
I verified the multiplicity bound and (2) under (1), the unconditional coset estimate (3) within the finite setup, the deduction of (5) from (4), the sufficient condition (6) and the restricted lower bound (7).
The cover condition in (7) concerns the actual distinct roots of the reduction and leaves the cyclotomic correction unrestricted.
The argument supplies neither a bound on arbitrary periods nor a construction of corrections of bounded cost.
This finding concerns the intermediate claim alone and gives no Task verdict.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context outside proof development and repair.
I formed my initial findings from the fixed candidate and the relevant mathematical bodies with assessment histories withheld, without proposer discussion, drafts or defenses.
For C231 v1 I initially used part D and the embedding calculation in C933 v35.
I then checked the detailed descent following the older assessment history, the relevant input decisions, review findings and bindings, and the local source evidence.

### Minimality and width

A single nonzero term cannot vanish at the unit $\alpha$.
Taking a vanishing subsum of least cardinality preserves the length bound, and removing its least power preserves vanishing at every nonzero point.
Monic division gives $P\mid F$ integrally.
If any nonempty proper subsum vanished at a conjugate, irreducibility would give divisibility by $P$ and hence vanishing at $\alpha$.
In particular $X^bF_+$ is proper and $F_+$ has nonzero values at all conjugates, including when it is constant.
For $|\gamma|>1$ the lower block bounds $|F_+(\gamma)|$ by $e^J|\gamma|^{a-b}$, and for $|\gamma|\le1$ the length of $F_+$ suffices.
The product of the values of $F_+$ is a nonzero integer, so $(b-a)\mu\le dJ$ with total logarithmic measure.
Summation gives $d\le w\le dW$, where the first inequality follows from divisibility.
In particular $W\ge1$.

### Cancellation and the certificate at the chosen prime

Each index in $F_r$ is $(e_i-r)/p$ for an exponent $e_i\equiv r\pmod p$, so $\deg F_r\le\lfloor w/p\rfloor\le K$.
Write each rational quotient by the primitive gcd $D_0$ as a rational scalar times a primitive integer polynomial.
The product of the two primitive factors is primitive by the content formula, so integrality of $F_r$ forces the scalar to be integral.
Since $\deg D_0\le K<d=[\mathbb Q(\alpha^p):\mathbb Q]$, the factor $D_0(\alpha^p)$ is nonzero.
Cancelling it there and dividing by the monic $P$ gives the integral divisibility (9) before any reduction.
This remains valid if the reduction of $D_0$ shares roots with $\bar P$ after substitution.

The root formula includes the leading coefficient, so $m(D_0)\ge0$ and $m(Q_r)\le J$.
Expanding into linear factors bounds $\ell(Q_r)$ by $2^{\deg Q_r}\exp m(Q_r)$.
For a nonconstant pivot $Q_{r_0}$ of degree $k$, reducing the other Bézout coefficients modulo this pivot leaves their products of degree at most $k-1+K$.
The remaining numerator is divisible by the pivot and yields a coefficient of degree at most $K-1$ when nonzero.
A nonzero constant quotient suffices by itself, including for $K=0$.
Thus the constant vector belongs to the rational span of the stated columns.

For a column basis of size $q\le2K+1$, restriction to the chosen $q$ independent rows is injective on its span.
Cramer's rule on these rows therefore gives the representation on every row, with integer coefficients after multiplication by the determinant $D_1$.
Expansion gives $0<|D_1|\le q!(2^Ke^J)^q<p$ for the very prime defining the residue classes.
The resulting constant identity rules out a common geometric zero even if degrees drop on reduction.
Coprimality over the rationals alone would leave this step open.

At a root of multiplicity at least $h$, all Euler derivatives of orders below $h$ of the multiple in (9) vanish.
In characteristic $p$ they act on the residue powers alone, giving the matrix $(r^i)$ with first row all ones.
The $h\le p$ residues are distinct, so evaluation in degrees below $h$ is invertible, including when one residue is zero.
Since $P(0)=\pm1$, the factors $\eta^r$ are invertible too.
The resulting common zero at $\eta^p$ contradicts the certificate.
This gives multiplicity at most $h-1\le s-1$ and (2) by summing to $d$.
A single class would already contradict the full degree of $\alpha^p$ under (1).

### One proper subsum for all exceptional cosets

For (3) the proof returns to the minimal $F$ and uses no size condition on $p$ from (1).
Two of the $B^{t-1}+1$ fractional-part vectors share a box, giving one positive difference $a\le B^{t-1}$ for all the exponents.
With $c=(a,T)$ we have $a/T=a_0/M$, so $M\le W$ gives $T=cM\le WB^{s-1}$, covering $T=1$.
Otherwise $\gcd(a_0,M)=1$ makes raising to $a_0$ a permutation of $U_M$.
The $c$ cosets are disjoint and each has $M$ points since $p\nmid T$.
The box inequalities put representatives of $a_0e_i$ in $[-M/B,M/B]$, and choosing just one per residue avoids splitting a coefficient even at the endpoints for $B=2$.
A nonzero Laurent expression becomes a polynomial of degree at most $2M/B$ after a shift, giving at most $2T/B$ points in total.

In a zero expression, the coefficient at zero sums exactly those terms with $M\mid e_i$.
Its vanishing at the representative persists over the whole coset since every such exponent is a multiple of $M$.
This defines the same integer polynomial $A$ on every exceptional coset and includes the constant term.
If all terms occurred, the resulting nonzero polynomial in $X^M$ would annihilate $\alpha^M$ in degree at most $w/M<d$.
Thus $A$ is proper, and minimality gives a nonzero integer resultant even if $\bar A$ is identically zero.

Let $L=\gcd(\bar P,\bar A)$.
Multiplying by $\bar P/L$ identifies $\mathbb F_p[X]/(L)$ with a subspace of the kernel of multiplication by $\bar A$ modulo $\bar P$.
Each distinct selected geometric root contributes at least one to $\deg L$ after scalar extension, including at a repeated root of $\bar P$.
A basis extending a kernel basis lifts to integral columns with determinant prime to $p$, and at least $b$ image columns have a factor $p$.
The determinant of multiplication by $A$ is therefore divisible by $p^b$.
Over the complex numbers evaluation diagonalizes the same multiplication since $P$ is separable.
Using $|A(\gamma)|\le e^J\max(1,|\gamma|)^w$ at each conjugate gives $b\log p\le dJ+w\mu\le sdJ$ once for the entire collection.
Adding the contribution of the nonzero expressions proves (3).

### Uniformity along the sequence

Put $L_d=\log d$.
Under (4), $1\le W\le L_d^{o(1)}$ and $0\le K\le W$ for all $p>d$.
The logarithm of the determinant bound is at most $(2K+1)(\log(2K+1)+K\log2+J)=o(L_d)$ uniformly.
For fixed $0<\delta<1$ the stated ceiling gives $(s-1)\log B\le L_d^{1-\delta/2+o(1)}=o(L_d)$.
Also $T/B\le d\exp(L_d^{1-\delta}-L_d^{1-\delta/2})=o(d/L_d)$.
The remaining term is at most $dL_d^{-1+o(1)}$ since $\log p>L_d$.
After division by $d/(s-1)$, each translate covers at most $L_d^{-1+o(1)}$ of the roots.
The union bound permits different translates and different admissible periods and gives both cover conclusions.

### The two uses of the integral presentation

The common Laurent shift leaves the circle maximum and all orders away from zero unchanged.
A joint minimum exponent of zero excludes a common factor $X$, and every other common nonunit factor would already divide the Laurent pair.
Thus the ordinary pair is coprime in $\mathbb Z[X]$.
The identity matrix gives precisely $H$, with $H\ge m(D)=\mu>0$.
Every root of $P$ is a nonzero nontorsion pole by irreducibility, positive measure and coprimality.

For $\mu\le1$ the denominator meets the hypothesis in C147 v295 (3).
Taking the full positive order at every nonzero nontorsion pole is a single admissible rule, and the selection is nonempty.
Its primitive polynomial divides $D$ integrally, so its measure is at most $\mu$ by additivity and nonnegativity on the quotient.
In the order argument the weight on the denominator and numerator rows is $(e_1-e_2)_+\le e_1$, unchanged by a common multiplier.
The box in v293 gives $n\ll e^{4H}$ and $\log(2+R)\ll(1+H)e^{4H}$, with logarithmic length $H_0\ll(1+H)e^{8H}$ for the two rows.
With one row bounding the selected orders, $Z_0\ll(1+H)e^{12H}$ gives $\log(2+Z_0)/Z_0\gg e^{-12H}$ by monotonicity and evaluation at the upper endpoint.
Cubing gives (10), which is immediate for $\mu>1$.

I checked the use of the last exceptional level in this estimate.
The derivative order is below the actual specialized multiplicity, whose logarithmic cost is bounded in v295 by the single-row application of v290.
The derivative direction on the smaller torus preserves vanishing there and removes the chosen divisor on the larger one.
The two height estimates then use the length of this derivative.
The resulting nonexceptional level selects the orders before specialization, and the same character lattice bounds all iterated sums of the support.
C345 v196 applies to the entire product, and the cyclotomic factor contributes zero logarithmic measure.
The grid estimate in that input uses the full relative orbit over a prime cyclotomic field, finite-place contributions for a nonmonic fiber and an upper limit from continuous truncations.

For the sparse multiple I checked that C147 v310 (8) keeps the integrality and coefficient conclusions of v293 for the same multiplier.
In the identity basis the analytic denominator with real coefficients has constant term $e^H$ and the two divided rows have combined squared coefficient sum at most two.
Indeed the Poisson extension of the maximum of the two boundary log moduli majorizes each log modulus by reflection of interior zeros, with the circle logarithms obtained by radial $L^2$ convergence.
Parseval on increasing radii gives the asserted mass bound.
For a rounded integer output with second moment $V$, comparison with probabilities proportional to $\exp(-j^2/(1+V))$ gives entropy at most $1+\log(1+\sqrt{\pi(1+V)})$.
The shift estimate in v310 holds for every set of at most $2|S|$ indices, so it applies to the rank-increasing rows chosen after $S$.
At $\tau=K_0^{-2}e^{-4H}$ the retained rows outside $S$ have total entropy $O(|S|)$ by v310 (2), and those inside cost at most $2H+\log K_0+O(1)$ per shift.
The input entropy is at least $2H+2\log K_0-\log2$ per shift, giving a collision for one sufficiently large absolute $K_0$.
A first differing polynomial coefficient would be on a retained row and have scaled separation at least four, which excludes such a difference.
The collision gives $GY_1+DY_2=0$ for the two digit differences, which must both be nonzero since one is nonzero.
Thus $Y_2/G=-Y_1/D$ is a common rational multiplier with both products integral and supported on $S$.
In a reduced fraction over the unique factorization domain $\mathbb Z[X]$ its denominator must divide both $G$ and $D$, hence is a unit.

Write this multiplier as $U$.
The product $UD$ is a nonzero integral multiple of $P$, so it has at least two terms.
For the same $U$, (5) of v293 with the combination $D$ gives a logarithmic coefficient bound $O(1+H)$ since $m(D)=\mu\le H$.
For the identity basis, each digit difference has modulus at most $2K_0 e^H$, which also gives the required coefficient bound directly.
Taking $s$ to be the size of the joint support and $J=\max(1,\log\ell(UD))$ gives $\log s\ll e^{8H}$ and $J\ll e^{8H}$.
By (6), $e^{8H}\le(\log\log d)^{1-8\epsilon}=o(\log\log d)$.
Also $\log(1+\mu^{-1})=O(1+H)$ by (10).
These give all three limits in (4).

### Shrinking records and the signed cost

The ceiling $\log2$ gives finitely many competitors of bounded degree below it by the coefficient bounds, so shrinking records have $d\to\infty$.
Strictness excludes a zero root and any proper factor of positive measure at most $\mu$.
Below the ceiling the leading and nonzero constant coefficients have modulus one.
Smyth's strict threshold gives reciprocity eventually, and inversion has no fixed root, so $d=2g$ and $P(0)=1$.
If $F_0=\mathbb Q(\alpha^n)$ had smaller degree, the extensions of each embedding of $F_0$ would all give the same modulus on $\alpha$.
For $\gamma=N_{\mathbb Q(\alpha)/F_0}\alpha$ this gives $\mu=[F_0:\mathbb Q(\gamma)]m(\gamma)$, counting extensions over the norm field.
The lower-degree unit $\gamma$ would contradict the strict record even in the equality case.
This verifies the power hypothesis for every positive $n$.

Cross multiplication in the residue field gives $Y=(PE-CR)/p$ integral, and $pY(\alpha)=C(\alpha)\alpha P'(\alpha)\ne0$ at every conjugate by separability and exclusion of torsion.
The leading coefficient $\pm1$ of $PC$ makes every joint finite-place maximum one, so the height in v1 is exactly the required integral.
For $B_0=XP'/P-g$, reciprocity makes $B_0$ purely imaginary on the regular circle.
Writing $\mathcal K(z)$ for the reflected kernel of C992 v1 gives $|B_0|=g|\Im\mathcal K|$ there, with $\Re\mathcal K\ge0$ and $\mathcal K(0)=1$.
Thus $\max(1,|B_0|/p)\le|1+(g/p)\mathcal K|$, whose logarithmic mean is $\log(1+g/p)$ by centered Jensen since it has no zeros or poles in the open disk.
The identity $Y/(PC)=E/(pC)-g/p+B_0/p$ gives the comparison in both directions with cost at most $\log3+\log(1+g/p)$.
This uses only the first two lines of v1 (3).

Removing the common integral Laurent gcd subtracts its nonnegative measure from the joint integral.
The reduced denominator still contains $P$ and divides $PC$ up to a monomial, so its measure lies between $\mu$ and $m(PC)=\mu$.
The surviving poles ensure nonconstancy.
If (7) failed, a subsequence would have cost at most $(1/8-2\epsilon)\log\log\log d$ for some fixed $0<\epsilon<1/16$.
The bounded comparison cost and $\mu\to0$ fit inside the remaining $\epsilon\log\log\log d$ eventually.
Then (6) gives (5) on that subsequence, contradicting full coverage by $(\log d)^{o(1)}$ admissible translates.

### Evidence and limits

I found the local source evidence adequate for these uses.
Den09 supplies the normalization, and Hay59 (1.2) gives the root sum after removing central zeros, with integrable boundary zeros of zero radial weight.
The JT26 audit makes the monic product convention explicit.
The primitive divisibility deductions use the content formula over $\mathbb Z$.
The constant endpoint qualification in the Smy71 coefficient lemma leaves the threshold used here intact.
I used the recorded degree and height inputs from AAS25 and the AV12 rational hypersurface bound only in its range of ambient dimension at least two.
In dimension one a nonzero rational nontorsion point has height at least $\log2$, and a point of degree $q\ge2$ uses Vou96 Corollary 2 in the form $q h>2/\log^3(3q)$ at statement depth.
I did not recheck Voutier's determinant proof or numerical parameters.

The mathematical texts through the last prose line with one final newline match the digests in R3288 and R3289 for C1028 v1 and in R2487, R2523, R2528 and R2554 for C147 v287, v293, v295 and v310 respectively.
The corresponding prefix of C147 v199 did not reproduce R1473's working-file digest.
I checked the current analytic denominator and entropy comparison directly above and used R1473 only to compare their scope.
R515 records a self-review, and R1890 independently checks the record descent.
I used the prior evidence below only for the indicated interfaces.
I did not repeat all earlier proofs, inspect external originals anew or assess historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G1028_v4.md#origin) | I checked the roles of the gap estimate and simultaneous approximation as mathematical context. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G1028_v4.md#statement) | I checked the measure, power degrees, sparse relation, prime, multiplicities and arbitrary translates in (1)–(3). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1028_v4.md#consequences) | I checked (4)–(7), the allowed sequences, uniformity and the cover quantifiers. |
| [Finding](#finding) | [Minimal relation](../../claims/Yin_C_G1028_v4.md#subsum) | I checked the conjugate nonvanishing and every consecutive gap in (8). |
| [Finding](#finding) | [Common factor](../../claims/Yin_C_G1028_v4.md#common) | I checked integral division, (9), quotient lengths, the degree cutoff and the determinant certificate at the chosen prime. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked all Euler equations, the residue matrix and the distinct-root lower bound. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G1028_v4.md#coset) | I checked both ranges of the subgroup order, the parametrization and the same proper subsum on every exceptional coset. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G1028_v4.md#norm) | I checked geometric root counts, nullity, integral column lifts and both bounds on the single determinant. |
| [Finding](#finding) | [Growing degree](../../claims/Yin_C_G1028_v4.md#sequence) | I checked the ceiling, both terms in (3) and division by the lower bound for the full root set. |
| [Finding](#finding) | [Integral presentation](../../claims/Yin_C_G1028_v4.md#presentation) | I checked the pole selection, (10), simultaneous support and length estimates, cancellation and the subsequence argument. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G1028_v4.md#limits) | I checked the single-period example and the restriction on the cover in the signed-cost conclusion. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | The earlier shortest-relation argument identifies the gap method used in (8). |
| [Finding](#finding) | [C345 v189](../../claims/Yin_C_G0345_v189.md#upper) | The gap proof uses only absence of a vanishing proper subsum and the length bound. |
| [Finding](#finding) | [C992 v27](../../claims/Yin_C_G0992_v27.md#period) | I compared the simultaneous choice of short residues and removal of the common divisor of the multiplier and period. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#loss) | I compared the lifted kernel basis argument in (17) with multiplication by the selected subsum. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#statement) | I checked the prescription in (1), the strict records and the integrality, poles and comparison in (3). |
| [Finding](#finding) | [C1028 v1 records](../../claims/Yin_C_G1028_v1.md#support) | I checked the reduction to reciprocal units retaining degree at every positive power. |
| [Finding](#finding) | [C1028 v1 height](../../claims/Yin_C_G1028_v1.md#height) | I checked the finite maxima, noncancellation and both directions of the circle comparison. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment with all leading coefficients, strict decreases and the norm argument. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(18) by the full embedding multiplicities in a power degree drop. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernels, the imaginary part and the centered logarithmic mean used in (10) there. |
| [Finding](#finding) | [C147 v295 poles](../../claims/Yin_C_G0147_v295.md#balance) | I checked (3) with the identity matrix and all positive orders at nonzero nontorsion poles when the denominator measure is at most one. |
| [Finding](#finding) | [C147 v295 orders](../../claims/Yin_C_G0147_v295.md#orders) | I checked the single-row multiplicity bound and the dependence of (1) on the box parameters. |
| [Finding](#finding) | [C147 v287](../../claims/Yin_C_G0147_v287.md#lower) | I checked the projection bound (4), the rational orbit and the separate individual height bound in dimension one. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the simultaneous conclusion (8) with the same integral products and coefficient bounds. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the mass bound (2) for every eligible set of retained indices. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked the lattice inclusion, change of width and degree of concentration in (3). |
| [Finding](#finding) | [C147 v310 stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked the stage choice, removed masses and treatment of the final residual mass. |
| [Finding](#finding) | [C147 v310 excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the translated level sets and the close and separated pairs in (7). |
| [Finding](#finding) | [C147 v310 radius](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the Gaussian tail and averaging after intersection with the box. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I checked coprimality in the integer polynomial ring and (4)–(5) for the denominator at the identity. |
| [Finding](#finding) | [C147 v293 digits](../../claims/Yin_C_G0147_v293.md#digits) | I checked the identity basis, the squared coefficient sum and the input entropy. |
| [Finding](#finding) | [C147 v293 rows](../../claims/Yin_C_G0147_v293.md#rows) | I checked the rank criterion, rounding and the common multiplier obtained from the two differences. |
| [Finding](#finding) | [C147 v293 recovery](../../claims/Yin_C_G0147_v293.md#recover) | I checked the coefficient bound on the same multiplier, specialized to the original denominator. |
| [Finding](#finding) | [C147 v293 pole rows](../../claims/Yin_C_G0147_v293.md#sharp) | I checked that the two integral rows preserve positive pole orders and give the input for v295. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I directly checked the Poisson majorant, reality, constant term and Parseval bound. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I directly checked the comparison with a discrete Gaussian at the reciprocal of one plus the second moment. |
| [Finding](#finding) | [C147 v290 selection](../../claims/Yin_C_G0147_v290.md#selection) | I checked that the single-row threshold selector is admissible in (1). |
| [Finding](#finding) | [C147 v290 sumsets](../../claims/Yin_C_G0147_v290.md#sumsets) | I checked the same lattice index for all dilates and the prescribed number of summands. |
| [Finding](#finding) | [C147 v289 flag](../../claims/Yin_C_G0147_v289.md#flag) | I checked the last exceptional level and the unique divisor at each nontorsion image point thereafter. |
| [Finding](#finding) | [C147 v289 derivative](../../claims/Yin_C_G0147_v289.md#derivative) | I checked that the derivative separates the divisor and preserves the required vanishing on the smaller torus. |
| [Finding](#finding) | [C147 v289 height](../../claims/Yin_C_G0147_v289.md#height) | I checked the degree estimate with the actual derivative order used in v295. |
| [Finding](#finding) | [C147 v289 selection](../../claims/Yin_C_G0147_v289.md#count) | I checked the selected product and translated character box before specialization. |
| [Finding](#finding) | [C147 v288 intersections](../../claims/Yin_C_G0147_v288.md#height) | I checked the two height bounds and the component hypotheses at each intersection. |
| [Finding](#finding) | [C345 v196](../../claims/Yin_C_G0345_v196.md#statement) | I checked (1) for the entire integral product with the indicated iterated support. |
| [Finding](#finding) | [C345 v196 descent](../../claims/Yin_C_G0345_v196.md#descent) | I checked the specialization error and preservation of measure and the sumset bound on the top row. |
| [Finding](#finding) | [C345 v161](../../claims/Yin_C_G0345_v161.md#layers) | I checked the regularization scale and the use of distinct imaginary frequencies. |
| [Finding](#finding) | [C345 v164](../../claims/Yin_C_G0345_v164.md#support) | I checked the horizontal estimate using the full orbit over the prime cyclotomic field. |
| [Finding](#finding) | [C345 v163](../../claims/Yin_C_G0345_v163.md#induction) | I checked that a torsion character specializes to a nonconstant power and leaves the top row measure unchanged. |
| [Finding](#finding) | [C345 v156 grid](../../claims/Yin_C_G0345_v156.md#grid) | I checked the finite-place contribution and the direction of the truncated grid limit. |
| [Finding](#finding) | [C345 v156 components](../../claims/Yin_C_G0345_v156.md#horizontal) | I checked torsion exclusions for the fixed curve and factorization in the torsion case. |
| [Finding](#finding) | [C345 v924](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity identity used for the normalized Gaussian translate inequality. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv 0905.0604v1 supplies natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | The local deduction includes the leading coefficient, central monomial and all root multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and treatment of boundary zeros on printed pages 3–4 of the TIFR electronic edition. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I used the monic product convention made explicit in the audit of Section 2 of arXiv 2610.33631v1. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content formula of Lemma III.6.11 on pages 162–163 for the primitive divisor and integral quotients. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 in the author edition, Section 1, pages 1 and 3–4, for nonzero nontorsion points of degree at least two at statement depth. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual irreducible unit. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I retained the inspection of pages 169–175 and the constant endpoint qualification in the coefficient lemma. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree conversion and Kronecker criterion for the nonempty nontorsion selection. |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U002.md#inputs) | I used the recorded degree comparisons, height conventions and arithmetic Bézout inequality of v2, pages 5–9. |
| [Finding](#finding) | [AAS25 limits](../literature/AAS25/Yin_U002.md#limits) | I checked the excluded dimension-one use of the essential minimum bound. |
| [Finding](#finding) | [AV12](../literature/AV12/Yin_U003.md#minimum) | I used Corollary 1.5 at statement depth for the rational union in ambient dimension at least two. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | I checked the scope of the Gaussian translate inequality and inclusion comparison in v3, pages 3–4 and 8. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used cyclotomic integrality and the stated rational irreducibility on pages 6–7 for the complete torsion orbits. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 on printed page 556 supplies the measurable-set inequality at statement depth for the specialized frequencies. |
| [Finding](#finding) | [Bil97 inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | I used the recorded statement of Theorem 5.1 on printed pages 474–475. |
| [Finding](#finding) | [Bil97 finiteness](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Only finiteness of maximal torsion subvarieties for each fixed curve enters the grid argument. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I checked the independent coverage of C1028 v1 for the record hypotheses, noncancellation and circle estimate. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I checked the second independent coverage of the same record and signed-height arguments. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent verification of the full power degrees for strict records. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I distinguished the self-reviewed norm identity from the independent check for records. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked the recorded kernel and boundary calculation for C992 v1. |
| [Finding](#finding) | [R2528](Yin_R_G2528_v1.md#finding) | I checked coverage of the modified derivative cost and the exponent in the pole estimate. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked the simultaneous coverage of the shift estimate, entropy saving, multiplier and coefficient conclusions. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked the identity specialization, recovery and pole-order interfaces in the reviewed presentation. |
| [Finding](#finding) | [R2487](Yin_R_G2487_v1.md#finding) | I checked the recorded projection estimate and its two dimension ranges. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | I checked the scope of the derivative and height estimates for selecting multiplicities. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | I checked the fixed-lattice argument and application to the complete selected product. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the historical separation and entropy checks with the current passages without assuming byte identity. |
| [Finding](#finding) | [R562 v196](Yin_R_G0562_v196.md#iterated-sumset-gap) | I checked the fixed-prime descent, preservation of the sumset estimate and uniform error absorption. |
| [Finding](#finding) | [R562 v164](Yin_R_G0562_v164.md#whole-proof) | I checked the uniform prime range, relative orbit and finite-place bounds recorded for the horizontal estimate. |
