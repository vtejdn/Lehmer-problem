---
author: Yin
---

# Extra poles and the degree cost of separating the record orbit

## Finding

At 2026-12-30T14:02 UTC I found no mathematical gap in the implication from (1) to (2), the alternative (3) or the conditional consequence of [C904 v325](../../claims/Yin_C_G0904_v325.md#statement).
I reviewed the entire working candidate with SHA-256 `13329873B47C2500DB67EC5F6F693EB96E7DCF388B14B791C9A52092E86820FE`.
Sheng Yin is the record author.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies before consulting the fixed input decisions, their selected review passages and the source inspections.
I received the task setting and delegation limits without proof development dialogue or a proposed verdict.
This finding covers the intermediate claim and the applicability of its inputs.
It leaves the construction of the required quotients open and makes no Task completion assessment.

### Records and the available permutations

The coefficient bound $2\binom ji$ at the ceiling $\log 2$ gives a finite set of competitors in each bounded degree, including constants.
Thus $\mu\to0$ forces $d\to\infty$.
Below that ceiling the leading coefficient has absolute value one, and deleting a zero root would contradict strict decrease.
The nonzero constant coefficient also has absolute value one by the root product.
Additivity would give a positive factor of smaller degree for any reducible record.
C933 v35 applies Smyth's bound eventually, and positive measure excludes torsion roots by irreducibility.
If a power of a root $\alpha$ dropped degree, then $L_0=\mathbb Q(\alpha^k)$ would be a proper subfield of $\mathbb Q(\alpha)$ for some $k\ge1$.
The relative norm $\gamma$ of $\alpha$ down to $L_0$ is a unit of lower degree.
Above each embedding of $L_0$ all images of $\alpha$ have the same modulus, so the positive logarithms sum to the positive part of the logarithm for the corresponding image of $\gamma$.
Each embedding of $\mathbb Q(\gamma)$ occurs $[L_0:\mathbb Q(\gamma)]$ times, giving $0<m(\gamma)=\mu/[L_0:\mathbb Q(\gamma)]\le\mu$ for the measure of its minimal polynomial.
This contradicts strict decrease even at equality.

Distinct roots therefore have nontorsion quotient.
At $\mu\le1$ the rational splitting field action in C995 v1 gives the stated $u$ and $b$ with pure even permutations supported on each block.
Only that rational action is needed, so one can take the auxiliary degree bound there to be one.
The coefficient field of the quotient remains arbitrary.

### From a subset to the covering sum

The box argument of C904 v309 applies directly to the given pair after a common monomial shift.
Its rank contradiction uses the normalized joint height and the common shift set, independently of the locations of the zeros of the denominator.
The signed minors give nonzero rows with height at most $2s_0H$.
Writing $t=\exp(4H)$, we have $\log(2s_0)\ll t^2$.
The first threshold in (1) ensures $q\ge s_0$ for large absolute $C$, and the second gives $t^2\ll(\log d)^{2/3}$.
Thus $s_0=d^{o(1)}$ uniformly in this range, leaving spare labels in a half of size at least $d^{2/3}$.
A single exponent would preclude any pole in the orbit.

Take one actual pole from each of $s_0$ distinct inverse pairs.
The nonzero denominator row annihilates the corresponding evaluation vectors, whose rank is unchanged over the splitting field since their entries already lie there.
In a minimal dependence the vector at the chosen $x$ belongs to the span of the others.
Every Euler derivative of $V$ of order below the minimum $l$ annihilates that span.
At a nonzero point the change from ordinary to Euler derivatives is triangular with diagonal entries $x^j$.
A supported three-cycle can move $x$ to any other allowed label of its half while fixing the other vectors, since those labels represent different pairs.
Conjugating just the dependence puts the new vector in the same span and leaves the coefficient tests in place.
This gives order at least $l$ outside a set of at most $s_0-1$ points in the half.

For $a=\operatorname{ord}_x U<l$ the derivative of order $a$ is nonzero at $x$.
Its vanishing vectors in that half span a space of dimension at most $s_0-1$.
Any extra vanishing vector beyond a basis chosen among them could be moved to $x$ while fixing that basis, contradicting nonvanishing.
Off both exceptional sets the numerator has order at most $a$, so even with common zeros there are at least $b-2s_0\ge d/(4u)$ actual poles in the orbit.

Transitivity gives miss probability at most $(1-1/(4u))^A\le1/(2d)$ at each point, so the union bound gives a covering tuple.
The highest principal part coefficient at each covered point is a nonzero polynomial in the phase because the summand indices give distinct powers, even for repeated automorphisms.
Finitely many exclusions leave a root of unity and ensure $U_*\ne0$.
A pole of the sum occurs among the poles of its summands.
Every conjugation preserves the orbit, zero and torsion, and permutes the algebraic points bijectively.
Hence each conjugate sum retains all the orbit poles and has at most $AE$ distinct extra poles of the specified kind.
This uses the count for the original quotient alone.

### Products, orders and incidence

Each product uses $A$ exponent choices in the same translated box, so the new translate is common and the radius is $AR$.
At an infinite place a coefficient involves at most $A s_0^A$ terms bounded by the product of the local pair maxima.
At a finite prime the ultrametric inequality removes the counting factor, and every phase has modulus one at all places.
Relative ramification and residue degrees give the extension weights at finite places and each complex embedding has the full number of extensions.
Averaging therefore gives $B_0$ with no extension degree loss.

Each row has projective coefficient height at most $B_0$ because its local coefficient maximum is bounded by the maximum over both rows at every place.
At rank $r\le l_0$ the maximal minors have projective height at most $rB_0+\log(r!)$.
The unique basis normalized on pivot columns is fixed by Galois, and each row is represented by signed minors and zeros up to a common scalar.
Primitive integral scaling converts its height into the logarithm of its largest coefficient modulus.
At most $l_0$ positions then give (5), including full rank.

Vanishing to order at least $j$ at a fixed nonzero point is linear in the row for every $j$.
Consequently the two minima agree separately with the minima on their conjugate lists.
On $\Omega$ every denominator order exceeds its paired numerator order by at least one, so even the least denominator order is at least $u_0+1$.
The minimizing indices can differ.

The rational lists make $Y$ Galois invariant, and each of its points is a zero of every denominator row, so $Y$ is finite.
Fix $\alpha\in Y$ and let $I_\alpha(\rho)$ indicate a pole of $f_*^\rho$ there.
The $p$ numerator basis vectors remain a basis under each semilinear action of $\sigma$.
At least one translated basis vector attains the minimum $u_0(\alpha)$, since higher vanishing on a basis would force it on the whole space.
Its paired denominator has order at least $v_0(\alpha)>u_0(\alpha)$.
Thus $\sum_i I_\alpha(\sigma\gamma_i)\ge1$ for every $\sigma$, with $\alpha$ held fixed.
Right translation permutes the uniform measure, giving $p\,\mathbb E_\sigma I_\alpha(\sigma)\ge1$.
Summing over $Y$ yields $\#Y\le pAE$ since each sum over points is at most $AE$.
This counts points once, allows arbitrary pole orders and uses no independence among the translated basis elements.

### The extra polynomial and the class measure

For each rational orbit in $Y$ take the primitive minimal polynomial with positive leading coefficient and multiply these polynomials to form $J$.
Separability and Gauss's lemma give exactly the simple roots required and degree $m_0=\#Y\le l_0AE$.
Every shifted denominator row contains each of these factors over the rationals.
Writing the rational quotient as a scalar times a primitive integer polynomial shows that the scalar is integral, since the primitive product has content one.
The nonzero integer quotient has nonnegative measure.
Thus $m(J)\le H_0$ by additivity and the row length bound.
For leading coefficient $c$ the inequality
\[
  \ell(J)\le |c|\prod_{\alpha\in Y}(1+|\alpha|)
             \le 2^{m_0}\exp(m(J))
\]
includes the full cost of a possible nonunit $c$.
For empty $Y$ the choice $J=1$ gives $m_0=0$ and zero logarithmic length, including when $E=0$.

Removing the common shift preserves all orders under consideration.
One preimage per old exponent and the separate coordinate for $J$ give a finite integral list with nonzero specializations at $(w,1)$, radius $R'$ and logarithmic lengths at most $H'$.
Rationality makes every component of the order vector constant on $\Omega$.
The denominator minimum is positive and the last component is zero.
Any nontorsion point with this vector has the strict inequality of minima, and the last component excludes every point of $Y$.
The entire class is therefore $\Omega$, with primitive simple-root polynomial $P$.

C147 v303 (1) applies to that complete nonzero order vector with the prescribed $\epsilon$ and no factor for the number of rows.
Preservation of relations on the doubled box preserves all exponent coincidences, so every new specialized row remains nonzero.
The returned class polynomial has positive measure at least $\exp(-\epsilon)\mu$ and at most $\exp(\epsilon)\mu$.
A primitive constant has zero measure.
A row indexed by a positive component contains this polynomial after a monomial shift, and its exponent span is at most $2(n+1)R'\|w'\|_\infty$.

Put $z=\log\log(3d)$.
Since $\log(2A)\ll z$, we have $\log(2l_0)\ll t^2+tz$ and $\log(2+B_0)\ll t^2+z$.
The inequality $\log(l_0!)\le l_0\log l_0$ gives $\log(2+H_0)\ll t^2+tz$.
Using $m_0\le l_0AE$ in both enlarged parameters gives $\log(2R'(1+H'))\ll t^2+tz+\log(2+E)$.
The vector bound and $n+1\ll t$ now give $\log(2\deg D)\ll t^3+t^2z+t\log((2+E)/\epsilon)$, as in (2).

### Two separate selections

If the gap fails, the minima decrease to zero.
Taking the first attaining degree through each earlier cutoff gives another strict record until the bounded initial range.
If the square root selection always failed on the tail, the reverse sequence of costs $1/\log d$ would decrease at least geometrically by a factor of two.
For the half degree selection, failure on the tail bounds each increase in the logarithm of the measure by $1/(x(\log x)^2)$ with $x=\log d$, since this threshold is below the cap one.
In reverse order $x$ increases by at least $\log 2$, so the costs are summable by the integral test.
Either persistent failure would give a uniform positive lower bound from the initial range.
Each selection is thus available separately under gap failure.

The chosen $\epsilon=1/(2(\log d)^2)$ is eventually strictly below both thresholds.
Since $\lfloor\sqrt d\rfloor\le\lfloor d/2\rfloor$ eventually and $M$ is nonincreasing, either selection gives $M(\lfloor\sqrt d\rfloor)>\exp(\epsilon)\mu$.
Under (1) this forces $\deg D>\lfloor\sqrt d\rfloor$.
Now $\log(1/\epsilon)=O(z)$ and $t^2z\le t^3+z^3$, with $z^3=o(\log d)$ uniformly in $H$.
Absorbing this last term gives the second branch of (3), and failure of either threshold in (1) gives a branch directly.
For fixed $H$ and $q\to\infty$ the first branch eventually fails, so $\log(2+E)\gg_H\log d$.
Decreasing the positive exponent absorbs the additive two.
A bounded-height construction on a subsequence of every shrinking sequence for one specified selection with $q\to\infty$ and subpolynomial or zero $E$ would therefore contradict failure of the unrestricted gap.

### Input evidence and limits

I found the cited source evidence adequate for these uses.
Den09 v1 supplies the total circle measure including circle zeros, with the normalized Weil height issue outside the formula used here.
Mil22 supports a finite Galois field for finitely many algebraic coefficients and roots and identifies the rational orbits.
Hun74 applies over the unique factorization domain $\mathbb Z$ after clearing monomial shifts.
I relied on the local source inspections and the fixed results at the scopes below.
My review excludes fresh audits of the external proofs and of the full chain behind each input.

In the notation of C904 v322 the factorization $X^r(A_k(t)-X^k)=fD$ allows poles at cofactor zeros in a quotient with this denominator, subject to cancellation.
This is motivation for counting actual poles.
For any positive integer $N$, the single pole of $1/(X-2^{1/N})$ is outside the unit orbit and has $N$ conjugates.
Indeed, if its degree is $h\le N$, the absolute norm $2^{h/N}$ is an integer, which forces $h=N$ and gives norm of absolute value two.
The example illustrates the distinction between an individual count and its Galois closure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v325 statement](../../claims/Yin_C_G0904_v325.md#statement) | I checked the measure, height, pole counts, uniform thresholds and both conclusions. |
| [Finding](#finding) | [C904 v325 context](../../claims/Yin_C_G0904_v325.md#origin) | I checked the cofactor motivation and the difference between the two pole counts. |
| [Finding](#finding) | [C904 v325 covering](../../claims/Yin_C_G0904_v325.md#cover) | I checked the dependence for a subset, the two derivative tests, transitivity and simultaneous preservation of poles. |
| [Finding](#finding) | [C904 v325 incidence](../../claims/Yin_C_G0904_v325.md#incidence) | I checked the product costs, rational descent, order minima and the count in (6) over the whole Galois group. |
| [Finding](#finding) | [C904 v325 separation](../../claims/Yin_C_G0904_v325.md#separate) | I checked integral divisibility, (7), the complete class, the relative error and the degree in (2). |
| [Finding](#finding) | [C904 v325 selections](../../claims/Yin_C_G0904_v325.md#selected) | I checked both earlier cutoffs, absorption, (3) and the scope of the sufficient construction. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the named continuation solely for the scope of the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted quantifiers for context. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reduction to reciprocal units and preservation of degree by the norm argument. |
| [Finding](#finding) | [C995 v1 assumptions](../../claims/Yin_C_G0995_v1.md#statement) | I checked the ceiling and the hypotheses on powers of a record. |
| [Finding](#finding) | [C995 v1 permutations](../../claims/Yin_C_G0995_v1.md#actions) | I checked the block sizes and pure even permutations on actual roots in the rational splitting field. |
| [Finding](#finding) | [C904 v313 heights](../../claims/Yin_C_G0904_v313.md#statement) | I checked the weights and maxima in the definition of the given pair height. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked change of field, monomial shifts and the local normalizations. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I checked the distinction between coefficient height and joint torus height. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common one-variable exponent set and the signed-minor height bound with arbitrary poles. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) for the two conjugate spans separately, including full pivot rank. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked the linear vanishing conditions and comparison of minima in (9). |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#statement) | I checked (1) and the earlier restriction on poles outside the orbit. |
| [Finding](#finding) | [C904 v310 existence](../../claims/Yin_C_G0904_v310.md#selection) | I checked the first attaining degrees and the geometric sum. |
| [Finding](#finding) | [C904 v310 dependence](../../claims/Yin_C_G0904_v310.md#block) | I checked the two span arguments for poles in different pairs and the available spare labels. |
| [Finding](#finding) | [C904 v310 products](../../claims/Yin_C_G0904_v310.md#cover) | I checked the covering, phase choice and (5) independently of the earlier exclusion of extra poles. |
| [Finding](#finding) | [C904 v310 lengths](../../claims/Yin_C_G0904_v310.md#short) | I checked the logarithmic estimates in (6) before separating the class. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#statement) | I checked the cap and the lower bound in (1) through half the degree. |
| [Finding](#finding) | [C904 v321 existence](../../claims/Yin_C_G0904_v321.md#comparison) | I checked summability in the argument for the existence of this selection. |
| [Finding](#finding) | [C147 v303 comparison](../../claims/Yin_C_G0147_v303.md#statement) | I checked (1) with the appended row, the full order vector, the enlarged radius and the specialized lengths. |
| [Finding](#finding) | [C147 v303 relations](../../claims/Yin_C_G0147_v303.md#lift) | I checked how preservation of relations keeps all specialized rows nonzero. |
| [Finding](#finding) | [C147 v303 orders](../../claims/Yin_C_G0147_v303.md#contact) | I checked the scope of the full multiplicity vector obtained by testing rows and pairs. |
| [Finding](#finding) | [C147 v303 classes](../../claims/Yin_C_G0147_v303.md#classes) | I checked that the comparison uses simple roots of a whole class with no loss per row. |
| [Finding](#finding) | [C147 v303 size](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the simultaneous error and the final dependence on the dimension and radius. |
| [Finding](#finding) | [C904 v322 notation](../../claims/Yin_C_G0904_v322.md#statement) | I checked the roles of the half polynomial and its cofactor in (6) for context. |
| [Finding](#finding) | [C904 v322 reversal](../../claims/Yin_C_G0904_v322.md#linear) | I checked the product factorization motivating possible extra poles. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded Section 1 convention on pages 1–2 for Laurent monomials, leading coefficients and circle zeros. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded splitting field, fixed field and orbit statements on pages 31, 37 and 42–46 of the 2022 book. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content formula of Lemma III.6.11 on pages 162–163 for the primitive divisor over the integers. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier review coverage of the record reduction, including the Smyth threshold and the lower-degree norm. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the earlier review coverage of the block bound and supported lifts. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the earlier review coverage of the normalized height under field extension. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the earlier review coverage of the common box, rational pivot rows and order minima. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the earlier review coverage of the original selection, span tests and covering product estimate. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I checked the earlier review coverage of the half degree selection and its existence argument. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked the earlier review coverage of the simultaneous comparison for finite lists and repeated rows. |
| [Finding](#finding) | [R2891](Yin_R_G2891_v1.md#finding) | I checked the earlier review coverage of the fixed-grade reversal used for context. |
