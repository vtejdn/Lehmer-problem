---
author: Yin
---

# Products of leading Laurent coefficients at fixed algebraic points

## Finding

At 2027-01-01T19:31 UTC I found **no mathematical gap** in the complete working argument of [C1028 v23](../../claims/Yin_C_G1028_v23.md#statement), including the scalar criterion, the interpolation consequence and the limits of uniformity.
I checked all 22,078 bytes of `mathematics/claims/Yin_C_G1028_v23.md` at SHA-256 `CB330FDC47DFAA96BE0EDC35FA089D0E3AB3D4D6D39881C8D3AFB47BC21CE6FD`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a separate context and took no part in developing or repairing the argument.
I received the fixed input, scope, review questions and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, source evidence and earlier reviews at the interfaces below.
This finding concerns an intermediate result and makes no Task decision.

### Heights and minimal relations

The factor $ef$ on a logarithm with $|p|=p^{-1}$ gives $-\operatorname{ord}_v(x)\log\mathrm N v$ at a prime above $p$.
The relative local degrees sum to the extension degree and the complex embeddings extend with that same total multiplicity.
Thus the common factor $1/D$ gives absolute heights, with both members of a complex pair counted.
The product formula cancels common scalars, gives $h(x^{-1})=h(x)$ and makes the sum of absolute logarithms equal to $2Dh(x)$ before division by $D$.
Restricting to two nonzero coordinates bounds their ratio height by the joint projective height.
In the height bound for a sum, the number of summands enters as a local factor only at infinity.

For the logarithm matrix in (6), rounding integer multiples of a nonzero real kernel vector would give unbounded integer vectors with bounded image.
Distinct vectors yield distinct monomials by independence.
Their degrees are bounded in the fixed field, and the primitive minimal polynomial formula bounds every integer coefficient by a binomial coefficient times $\exp(dh)$ in degree $d$, including the leading coefficient.
Finiteness proves injectivity, and the positive minimum on the unit sphere gives (6).
Applying finiteness to powers also proves positivity of the height of every nontorsion point.

For (8) take $K_0=\mathbb Q(\gamma_1,\ldots,\gamma_t)$ and a fixed finite $S$ containing the archimedean places and the supports of the finite valuations of the generators.
There are finitely many pairs, so a sequence violating (8) has a subsequence on which every distance divided by $J_0=1+h_{\rm pr}(a)$ is bounded or tends to infinity.
Choosing the sequence with normalized maximum tending to infinity gives at least two classes, since bounded normalized distance is transitive by the triangle inequality.
Minimality excludes a zero class sum and excludes every vanishing subsum among the remaining classes after division by the negative of the distinguished term.
Dividing all coefficients by the same $a_j$ gives height at most $J_0$ for each ratio.
The offsets within a class cost $O(J_0)$ by the elementary upper bound for monomial height, so $h(a'_A/a'_{A_0})=O(J_0)$ even with cancellation.
The constants within this contradiction may depend on the subsequence.

For each remaining $A$ the normalized outside sum is at most $2h(a'_A/a'_{A_0})$ since the monomial is a unit outside $S$.
By (6) the height of that monomial divided by $J_0$ tends to infinity, so $h(y_A)/J_0$ does too.
With one remaining class $y_A=1$ contradicts this directly.
With $m\ge2$ remaining classes every coordinate eventually satisfies the inequality for the same fixed $0<\delta<1/(m(m+1))$.
The resulting nondegenerate tuples belong to a finite set by Xiao's Lemma 2.11, contradicting divergence.
Repeated exponent vectors cause no problem since the argument keeps the terms labelled.

### Descent and vanishing orders

In a finite Galois extension of $\mathbb Q$ containing the data, the subgroup fixing $K_0$ preserves the conjugate span and the equation with entries $\gamma^{u_j}$.
Projection onto the $r$ pivot columns is an isomorphism on that span.
The unique inverse images of the standard vectors are fixed by the subgroup, so the normalized rows belong to $K_0^l$.
Multiplication by the common pivot minor turns each row into signed maximal minors and zeros.
At infinity determinant expansion costs at most $r!$ times the product of the row maxima and at finite places it costs just the product.
Conjugation preserves height, giving $r h_{\rm pr}(a)+\log(r!)$ independently of the extension degree.

Each minimal sublist of a normalized row uses nonzero entries and has projective height bounded by that row's height.
Its indices therefore satisfy (8) over $K_0$.
Every component of the graph contains whole sublists from each partition it meets, so the restriction of every normalized row to that component still annihilates the monomial vector.
Linearity gives the same property for the original row.
All original entries are nonzero and the original relation is minimal, forcing a single component.
A simple path has at most $l-1$ edges, which gives the claimed constant over arbitrary coefficient fields.

For a row with $s$ terms the first $s$ Euler evaluations use a Vandermonde matrix on distinct integers times an invertible diagonal of powers of $\alpha$.
This includes negative exponents.
In the local variable $t=X/\alpha-1$ the first nonzero Euler value at order $i<s$ is $i!$ times the leading coefficient since $\theta=(1+t)d/dt$.
For the threshold one can choose $D_0>C_0(1+k+k\log(1+kD_0))$ by sublinear growth of the logarithm.
Using $\log(1+J)\le J$ gives the required strict inequality for every $J\ge0$.

At each order $q<i$, expanding $(b+r_j)^q$ with the block minimum $b$ removes all lower powers by the preceding block identities.
The remaining total sum is zero.
After omitting zero multipliers its coefficients cost at most $J+k\log(1+kT_0)$ because the multipliers are integers and $0\le r_j\le kT_0$.
Every minimal sublist stays inside one block by (8), and an empty support already gives zero on every block.
The induction starts with zeroth powers equal to one.
At order $i$ the lower powers again disappear, leaving exactly (9).
For orders $i,j_0$ the numerator multiplier $j_0!$ and denominator multiplier $i!$ give the correct ratio, including common zeros and poles.
The joint maximum incurs the offset bound and a single factor $k!$ at infinity, with no increase at finite places.
The total support count stays at most the original pair bound $k$.

### Products and bounded torus height

In (11) each coefficient is a single product with a possible factor $-c_{\ast}$ because coincident exponents keep separate labels.
The product of the joint local maxima times $\max(1,|c_{\ast}|_v)$ bounds them all.
There are at most $2k^t$ labels, so restricting to any minimal relation gives diameter at most $C_{\ast}D_{\ast}$ with $D_{\ast}=1+J+h(c_{\ast})$.
A gap larger than this in any coordinate separates entire relations.
Summing the identities with one coordinate block fixed recovers the full factors in every other coordinate.
For a block with nonzero denominator value, division using $c_{\ast}=\prod_i y_i$ now recovers $y_i$ itself.
Such a block exists because the denominator value is nonzero.
Subtracting the common block minimum leaves exponents between zero and $k C_{\ast}D_{\ast}$.
At each place the joint maximum after evaluation costs at most the joint coefficient maximum times $\max(1,|\alpha_i|_v)^{k C_{\ast}D_{\ast}}$ and an extra factor $k$ at infinity.
Summing gives
$$
h(y_i)\le h_{\rm coeff}(A_i,B_i)+\log k+k C_{\ast}D_{\ast} h(\alpha_i).
$$
This proves (1), including the singleton case.
For a nonzero dependence vector $m$, the monomials $X^{N m_i}$ over one have two terms per pair and joint height zero.
The product is torsion and a coordinate with $m_i\ne0$ has height $N|m_i|h(\alpha_i)$.

I checked the one-variable use of C904 v284 (1)–(3) with a simultaneous Laurent shift and arbitrary common factors.
Its analytic division bounds each Taylor square sum by one also for complex coefficients.
The first independent rows transform triangularly with diagonal $e^{-L_\sigma}$, so their maximal minors have joint height at most $pT$ in rank $p$.
The averaged mass has total at most two and the disjoint increments in C147 v203 give at most $d_0$ enlargements and $|S|\le N(H)/2$ for the shift set there.
At full column rank $p=2|S|$, at least $p/4$ retained rows have mean squared norm at most $\epsilon$.
The mean log absolute determinant after division is at most $p(\log(\epsilon)/8+\log(2)/2)<-p(H+1)$, contradicting the product formula lower bound $-pT$.
The cofactor relation on a basis and one extra column thus gives $FV=GU$ with both entries nonzero, at most $N(H)$ terms and joint coefficient height at most $N(H)(H+1)$ over the original field.
Equality of rational functions preserves the leading Laurent coefficient even when both new rows vanish.
Taking the maximum over the finitely many possible counts in (1) proves (2).

### Fields of scalars

Conjugation permutes the embeddings and finite places, and formal substitution transports every leading coefficient to the conjugate point.
Interchanging the rows preserves both presentation heights and inverts the leading value.
Since both automorphisms fix $c$, the product for the two independent images is $\rho(\beta)/\rho'(\beta)$ of height at most $2h(\beta)$.
The first value gives $h(c)\le h(c\rho(\beta))+h(\beta)$.
This proves (4) and (5).
Only finitely many ordered pairs among the absolute conjugates can occur for a fixed $\alpha$, so one maximum works over all eligible $E$.

If the pair condition fails, each image $\alpha'$ is dependent with $\alpha$.
Both exponents in a nontrivial torsion relation are nonzero and their absolute values agree by equality of the positive heights.
Thus $\alpha'$ is a root of unity times $\alpha$ or $\alpha^{-1}$.
After taking one common multiple $l$ of the orders, every automorphism over $E$ fixes $c_N=z+z^{-1}$ for $z=\alpha^{lN}$.
The fixed field property gives $c_N\in E$, and $c_N=0$ would imply $z^4=1$.
At each place the smaller summand has modulus at most one, so the larger is bounded by $\max(1,|c_N|_v)$ with an additional factor two at infinity.
Summing gives $h(c_N)\ge 2lNh(\alpha)-\log 2$.
The numerator $X^{lN}+X^{-lN}$ over one has three coefficients in total, all one, and has modulus at most two on the circle.
Thus $k=3$, $J=0$ and $T\le\log 2$.
This disproves each universal estimate with $\beta=1$.
Over $\mathbb Q$ the same failure leaves at most two conjugates of $\alpha^l$, impossible under the stated degree hypothesis.

### Interpolation and dependence on the point

For a strict record of degree $d>2$ in C933 v35 a zero root is removable and a proper factor of positive measure would contradict the drop.
The measure is below $\log 2$, so both the leading coefficient and the nonzero constant term have modulus one.
The roots are nontorsion units by irreducibility and positive measure.
If $L=\mathbb Q(\alpha^n)$ had smaller degree, the equal moduli over each embedding of $L$ would give $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$ for $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$.
This yields a lower degree competitor of positive measure at most $m(P)$, including the equality case.
Thus the criterion applies separately to each such record.

In the interpolation problem the unit has inverse in $\mathbb Z[\alpha]$, whose quotient modulo $M$ is finite.
An admissible positive $L$ exists and the prescribed constant representative is integral and nonzero.
In the local variable the denominator starts with $(\alpha^L-1)t$, so the leading coefficient of the quotient at its simple pole is $1/M$.
The finite maxima are one by integrality and the constant coefficient of $G$.
At each embedding the factor $X^L-1$ contributes zero and the linear factor contributes $\log^+|\sigma\alpha|^{-1}$, including its leading coefficient.
Circle zeros have integrable logarithms, so subtraction almost everywhere and averaging give $T(B,G)=J(B)+h(\alpha)$ by the unit property.
If the infima stayed bounded along a subsequence, choosing representatives with cost at most the corresponding infimum plus one would give a single bound on $T$ there.
Equation (5) with $\beta=1$ would then bound $\log M$.
This proves (12) simultaneously over the stated choices without a condition on reducing a sparse denominator or factoring $M$.
Applying (4) to any presentation of that same quotient gives the stated positive multiple of $\log M$ minus one for fixed $k$.

For $N\ge3$ the cubic has signs $+,+,-$ at $-1,0,1$ respectively and no rational root.
Its end behavior gives roots in $(-\infty,-1)$, $(0,1)$ and $(1,\infty)$.
Opposite roots would force the third to be zero by the trace.
Distinct moduli ensure degree three for every positive power.
The equation gives $X^2+X^{-1}=N$ at each root with the claimed presentation bounds.
This forces dependence on the point in the scalar bounds and also in the product bounds by taking this function and its reciprocal at two independent images.
The coefficient estimate gives total logarithmic measure at least $\log(N/3)$.
The example supplies no shrinking sequence, and the qualitative separation at fixed points gives no uniform rate in (12) or uniform gap for integer polynomials.

### Source scope

I found the recorded source evidence sufficient for these uses.
I accepted the height normalization of Smy08, arXiv v2, Sections 1–4, the finite valuation convention of BGH21, arXiv v5, Section 2, and the finite splitting field statements of Mil22, Kea Books edition, Chapters 2–3.
For Xia24, arXiv v3, I checked the use of Lemma 2.11 on page 11 against the recorded Definition 1.2 and Remark 2.9, with the local degree weights divided by the absolute field degree.
Only the coordinatewise finiteness statement enters the separation argument.
The root formula uses the probability normalization of Den09, arXiv v1, Section 1, and the centered Jensen formula of Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4, with the recorded boundary justification.
I relied on the local source inspections and did not recheck the original external proofs, including Evertse's proof behind Xiao's statement.
The comparison with C1028 v22 supplies no premise for the estimates here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v23 comparison](../../claims/Yin_C_G1028_v23.md#origin) | I checked the distinction between fixed points and the earlier varying point estimate. |
| [Finding](#finding) | [C1028 v23 statement](../../claims/Yin_C_G1028_v23.md#statement) | I checked the height conventions, all quantifiers in (1)–(5) and the exception to each scalar bound. |
| [Finding](#finding) | [Exponent distances](../../claims/Yin_C_G1028_v23.md#heights) | I checked finiteness in bounded degree, the real kernel argument and (6). |
| [Finding](#finding) | [Fixed field relations](../../claims/Yin_C_G1028_v23.md#relations) | I checked the subsequence, class sums and separate almost-unit inequalities in (7)–(8). |
| [Finding](#finding) | [Coefficient fields](../../claims/Yin_C_G1028_v23.md#descent) | I checked the normalized rows, restriction to components and uniformity in the coefficient field. |
| [Finding](#finding) | [Vanishing orders](../../claims/Yin_C_G1028_v23.md#derivatives) | I checked the offset induction, the factorials and the joint height in (9)–(10). |
| [Finding](#finding) | [Product comparison](../../claims/Yin_C_G1028_v23.md#product) | I checked (11), block restriction, the dependence example and the passage to (2). |
| [Finding](#finding) | [Scalar criterion](../../claims/Yin_C_G1028_v23.md#field) | I checked conjugation, the finite maximum over pairs and both failed bounds for exceptional fields. |
| [Finding](#finding) | [Order interpolation](../../claims/Yin_C_G1028_v23.md#application) | I checked the simple pole, the finite maxima, the infimum in (12) and the bound for every sparse presentation. |
| [Finding](#finding) | [Variation of the point](../../claims/Yin_C_G1028_v23.md#limit) | I checked irreducibility, degrees of powers, the presentation and growth of the total measure. |
| [Finding](#finding) | [C1028 v22](../../claims/Yin_C_G1028_v22.md#statement) | The comparison concerns rational scalars at units of restricted total measure. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, the degree divisor and the bounded degree argument. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula and invariance under extending the field. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I matched the integer ideal orders and absolute prime norms. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local multiplicities and norm identity (16). |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I compared the finite sign and common degree normalization in (1). |
| [Finding](#finding) | [C345 v436](../../claims/Yin_C_G0345_v436.md#small-coefficients) | I checked the comparison with its minimal subsum argument and the separate height tests. |
| [Finding](#finding) | [Xia24 edition](../literature/Xia24/readme.md#edition) | I identified the preprint version and page numbering for the lemma. |
| [Finding](#finding) | [Xia24 U001 conventions](../literature/Xia24/Yin_U001.md#almost) | I checked the place weights and the scalar case of Definition 1.2. |
| [Finding](#finding) | [Xia24 U001 lemma](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | I checked the domain, threshold and nondegeneracy in Lemma 2.11. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#descent) | I checked the determinant bound (5) and the unique pivot normalization. |
| [Finding](#finding) | [C1028 v20 descent](../../claims/Yin_C_G1028_v20.md#descent) | I checked the use of the subgroup fixing the point field. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and the orbit of a conjugate over each intermediate field. |
| [Finding](#finding) | [C1028 v20 derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked the Euler order and block expansion used again with the new gap estimate. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1)–(3) for a pair in one variable with common factors allowed. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both determinant bounds. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic denominator and the square sums used over complex embeddings. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the averaged mass contradiction and the cofactor relation. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the shift count for mass at most two. |
| [Finding](#finding) | [C904 v284 Laurent shift](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the common shift clearing negative exponents in one variable. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease and the norm obstruction to a degree drop. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable formula with the leading coefficient. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and logarithmic integrability. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the monomial convention and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity and the qualification about the electronic display. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | The one-variable determinant and translate checks concern the same mathematical body of C904 v284. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | The local weight calculation covers fractional coefficients and field extension. |
| [Finding](#finding) | [R562 v568](Yin_R_G0562_v568.md#finding) | The use of Lemma 2.11 includes a height test for every surviving coordinate. |
| [Finding](#finding) | [R562 v578](Yin_R_G0562_v578.md#finding) | The source check identifies the Cartesian power of the scalar almost-unit set. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | The pivot and minor checks cover the rational case underlying the descent. |
| [Finding](#finding) | [R3348](Yin_R_G3348_v1.md#finding) | The Euler matrix and the uniqueness of the normalized rows apply over the chosen point field. |
| [Finding](#finding) | [R3349](Yin_R_G3349_v1.md#finding) | The local coordinate calculation includes negative exponents and the first nonzero factorial. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | The norm comparison includes equality of the measures at a smaller degree. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | The source comparison distinguishes the circle normalization from the Jensen deduction. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | The recorded check addresses the electronic display at the centered formula. |
