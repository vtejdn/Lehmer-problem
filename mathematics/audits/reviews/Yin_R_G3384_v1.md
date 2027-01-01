---
author: Yin
---

# Independent review of inverse Frobenius representatives and the numerator over a substituted polynomial

## Finding

At 2027-01-01T17:26 UTC I found no gap in (1)–(5), the characterization in (3) and (9), or the upper estimate for the [working candidate C1036 v2](../../claims/Yin_C_G1036_v2.md#statement).
This finding covers the entire mathematical argument at SHA-256 `2F06767CC008D9A6369782F293240C3E43BC15F2E564AB0B4F96A6C46711E693`, computed on the complete working file.
The bound in (2) holds for every omitted set of the stated size, and the coefficient bounds apply to every admissible integral Laurent correction.
The conclusion controls the length of $R$ with its span penalty.
It leaves the joint circle integral and the unrestricted Mahler measure problem open.

Sheng Yin is the human record author.
I reviewed the proof as a delegated agent in a fresh isolated context with no role in its development or repair.
I formed my initial findings from the candidate and the relevant mathematical arguments in its cited claims with assessments withheld.
I then checked the applicable input decisions, review evidence and cited source units.
I received no development dialogue, defense or earlier verdict on this candidate.
This is an intermediate proof review with no Task decision.

### Heights and products

For a prime of ramification index $e$ and residue degree $f$, the finite log modulus is $-\operatorname{ord}(a)f\log p$.
This equals the usual log modulus multiplied by $ef$ and includes denominators.
The relative products of ramification index and residue degree sum to the extension degree above each prime, and the number of extensions of each complex embedding is the same degree.
The ideal norm identity applied to a quotient gives the product formula with both complex embeddings counted in a conjugate pair.
These checks justify extension of the field, cancellation of a common scalar, $h(a^{-1})=h(a)$ for $a\ne0$, and $h(y)=h(x)/p$.
The unit $x$ makes $y$ a unit at every finite place.
Changing the root multiplies each coordinate by a root of unity with modulus one at every place of a common field.

All $v_i$ are units above $p$ because their reductions are invertible, so inverse products retain the stated congruence.
Two expressions for one element give $y^{r-r'}\in K$, which forces $p\mid r-r'$ by Bézout and the power hypothesis.
For $r=pm$ the product reduces to $\bar x^m t^{-pm}=1$ even in the presence of nilpotents.
For a nonidentity element $w$ of this kernel, $\operatorname{ord}_{\mathfrak q}(w-1)\ge e_{\mathfrak q}$ above $p$.
The contributions to $h((w-1)^{-1})$ there total at least $\log p$ after division by the field degree.
The triangle inequalities cost at most $\log 2$, so the kernel has no nonidentity torsion for $p\ge3$.
A torsion element has its $p$th power in this kernel and hence equal to one.
The equation $x^r v^p=1$ forces $p\mid r$, again by Bézout, and then the element itself lies in the kernel.

Torsion freeness makes the integer relation subgroup saturated, so passage to the rational quotient preserves distinct elements and gives the asserted invariant order.
The different nonzero labels distinguish all selected generators from one another and from the identity.
The increasing chain of products has $(j+1)+(p-j+1)-1=p+1$ terms even with overlapping subsets or tied heights.
Two distinct terms of equal label have quotient height at most $2(q_j+q_{p-j})$ by the local product bounds.
This gives (1) since the sum over $j$ counts each ordered height twice and the average of $i/p$ for $1\le i<p$ is $1/2$.

### Deletions and the determinant

The independence condition on $I$ quantifies over every enlarged set $J$ of at most $k$ rows.
Thus each witness $J_i$ to failure after adjoining $i$ still leaves the old rows independent on its allowed columns.
This proves (7) with fixed individual exceptions, also when the old set is empty.
If $r=k$, rank on the columns for $J=I$ gives the required minor.

For $r<k$, at every positive remaining size $s$ the retained coefficient rows include the coordinate basis.
A recurrence for every $i$ would give $B^p=x^{-1}\operatorname{Id}_s$ by periodic scaling, hence $(\det B)^p=x^{-s}$.
Since $1\le s\le k-1<p$, this contradicts the power hypothesis even when $k=p$.
For a failing index, shifting the representation moves a bad column $j+1$ to $j$ modulo $p$.
The wrap multiplies the equality by the same nonzero scalar on both sides.
Substitution of the representations of $u_{i+1}$ and all $u_{a+1}$ therefore gives the stated nonzero coefficient relation outside (8).
Eliminating a row applies one linear substitution to all coefficient rows, preserving periodic scaling and the surviving coordinate rows.
Every representation retains its own original $Z_j$ together with the enlarged common exceptional set.

Across $r$ eliminations the sets $Z_{a+1}$ come from the original $r$ indices and contribute at most $rk$ distinct initial translates.
The two exceptions for each failing index contribute at most $2rk$ more, counting the shift in $Z_i-1$ on insertion.
After insertion each further step retains a translate and shifts it by minus one, so even repeated insertions of a fixed $Z_{a+1}$ give only offsets $0,-1,\ldots,-(r-1)$ for its constituents when $r>0$.
Including the final individual set, at most $3r^2k+k\le3k^3$ translates are needed, also for $r=0$.
Their union has size at most $3k^3t_0<p$ for arbitrary $E$.
At size zero this leaves a zero entry in a row of nonzero elements, a contradiction.

The twist by $x^{-\lfloor(i+j)/p\rfloor}$ gives exactly $t^{-i-j}$ modulo the full ideal.
The first pivot is a unit above $p$, so clearing its column makes each of the other $k-1$ rows divisible by $p$ there, including the full ramification index.
Row and column scaling by powers of $y$ gives the allowed $b_i$ and preserves the determinant modulus at every finite place in $K(y)$.
With the maximum over all of $A$, the finite determinant bound gains $|p|_{\mathfrak q}^{k-1}$ above $p$ since that maximum is one there.
The product of the Euclidean row norms costs at most $k^{k/2}$ times the $k$th power of the maximum at each embedding.
The nonzero determinant thus gives $kH\ge(k-1)\log p-(k/2)\log k$.
For $k=1$ this gives $H\ge0$, and for $k=p$ the hypothesis allows the full set.

### Poles and Laurent sections

The probability circle integral and the centered Jensen formula give $\log|c|+\sum_i\log^+|z_i|$ after removing any power at zero.
Boundary zeros are logarithmically integrable and contribute zero to the correction.
For $P$ this gives $\mu=d h(x)>0$ since a unit of height zero has powers of bounded degree with all conjugates of modulus one, so the coefficient bounds give only finitely many possible minimal polynomials and two powers must coincide.
At a strict record below $\log 2$, the leading and nonzero constant coefficients have modulus one, a zero root is removable, and a proper factorization would yield a positive competitor of smaller degree.
A $p$th root inside $K$ would be a unit of degree at most $d$ and positive total measure at most $\mu/p$, contradicting minimality even among competitors of degree $d$.

For $P(z)=0$ one has $h(z^p)=p h(z)>h(z)$, so $Q(z)\ne0$.
The linear term of $P(z(1+u))$ is $zP'(z)u$ with nonzero coefficient.
The prescribed pole coefficient is therefore equivalent to $pF(z)=zP'(z)Q(z)$.
Vanishing at every simple root gives divisibility by $P$ after clearing negative exponents, and monic division gives an integral quotient.
Restoring the Laurent shift proves the converse in (3).

In the Laurent ring over $\mathbb F_p$, cancelling $\bar P$ after $\bar Q=\bar P^p$ proves necessity and sufficiency of (9).
In particular every coefficient of a negative power is divisible by $p$.
The unit constant term makes every root $\gamma$ nonzero.
For the summand indexed by $\gamma$, the powers $X^\ell$ for $1\le\ell\le p$ carry factors $\gamma^{p-\ell}$.
At section variable $Z=\gamma^p$ every other summand vanishes and the remaining product is $\bar P'(\gamma^p)$ by the Frobenius permutation.
Section zero takes $\ell=p$ and contributes the extra $Z=\gamma^p$.
Thus for all $0\le i<p$ the negative sign in (9) gives $\bar R_i(\gamma^p)=-\gamma^{p-i}\bar P'(\gamma^p)$.
Squarefreeness gives the identity in the quotient algebra, whose Frobenius is bijective and whose $Z$ is a unit.
Evaluation at $\bar x$ preserves the identity without any assumption that the evaluation map is an isomorphism.
Since $xP'(x)$ is invertible modulo $p$, the displayed $v_i$ are integral above $p$ and reduce to $t^{-i}$.
Consequently every $R_i(x)$ is nonzero for every admissible lift.

### Length, thresholds and upper estimate

Multiplication by $-xP'(x)y^{-j_0}$ changes all coordinates together and puts every exponent in $[0,D]$ even for $j_0<0$.
Finite log maxima are then nonpositive and the embedding bounds add at most $D h(y)=D\mu/(pd)$ to $\log\max_{i\in A} C_i$.
If fewer than $p/(3k^3)$ indices meet the weak threshold in (4), the remaining set is nonempty and satisfies the strict deletion hypothesis.
Its strict upper bound contradicts (2).
Equality at the threshold counts toward the large indices, and summing their contributions gives exactly the denominator $3k^{7/2}$ in (4).

For all odd primes, $2\log p\le\lceil2\log p\rceil\le\min(p,3\log p)$.
At $p=3$ this choice is $k=3$ and every admissible deletion set is empty for each $k$.
The full set also permits every $k$ for larger primes.
Thus $(\log p)/k\le1/2$ at the chosen $k$, yielding both stated logarithmic estimates with absolute losses.

The residue in (9) is nonzero by squarefreeness and has degree at most $pd$.
Centering its coefficients gives an admissible polynomial supported in $[0,pd]$ with length at most $(pd+1)(p-1)/2$.
Its penalized log length is at most $2\log p+\log d+\mu$.
For fixed $P$ this and (5) give the asserted asymptotic for the infimum.
Only finitely many primes divide the discriminant, and roots in $K$ for unbounded primes would have positive measures tending to zero at bounded degree, contrary to coefficient finiteness.
The estimates allow cancellation in the original rational function.

### Input evidence

I checked the local degree and norm calculation (16), the scalar product formula and the extension rule against the selected evidence in [R2203](Yin_R_G2203_v1.md#finding), [R2213](Yin_R_G2213_v1.md#finding), [R2214](Yin_R_G2214_v1.md#finding) and [R2875](Yin_R_G2875_v1.md#finding).
I checked the degree cutoff and the record convention against [R1890](Yin_R_G1890_v1.md#finding).
I used the cited local literature inspections at the editions and passages below without reopening the original source proofs.
Den09 supplies the circle convention and Hay59 supplies the centered formula, with the factor $d$ in the height conversion checked separately.
The final comparison with C1028 uses only the definition of its joint integral.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1036_v2.md#origin) | I checked the introductory description of the two bounds and the fraction of indices that can be omitted for fixed $k$. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1036_v2.md#statement) | I checked the local conventions, all lifts including $v_0$, the ordering with repetitions and the quantifiers in (1) and (2). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1036_v2.md#application) | I checked the pole equivalence, the record observation, the hypotheses on $P$ and all conclusions in (3)–(5) including the upper estimate. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G1036_v2.md#products) | I checked the intrinsic label, (6), torsion, product counting and the average in (1). |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G1036_v2.md#minor) | I checked the choice of rows, (7), the shift and substitution in (8), and the cumulative exceptional set for arbitrary omissions. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1036_v2.md#determinant) | I checked divisibility at the full ideal, the unit rescaling, the determinant bounds and root independence. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G1036_v2.md#sections) | I checked (9) in both directions, the centered lift and every section including zero under inverse Frobenius. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G1036_v2.md#length) | I checked the Laurent shift, span cost, threshold count, asymptotics and the limitation concerning cancellation. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked scalar invariance and extension of the local maxima to the field of the chosen root. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local multiplicities and ideal norm identity (16) underlying the product formula. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the fractional ideal and projective height conventions used in C904 v313. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict records in (9) against all integer competitors up to the given degree. |
| [Finding](#finding) | [C1028 v20](../../claims/Yin_C_G1028_v20.md#statement) | I identified the joint circle integral in the closing comparison without invoking the bound on a leading coefficient. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height, the leading coefficient and degree conversion in arXiv v2, Sections 1–4, pp. 322–327. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer ideal orders, ramification and absolute norms in arXiv v5, Section 2, p. 4. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability integral in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 roots](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum from Jensen’s formula with multiplicities and Laurent shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pp. 3–4. |
